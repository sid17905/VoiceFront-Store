package com.voicefront.voicefront

import android.Manifest
import android.content.pm.PackageManager
import android.media.AudioFormat
import android.media.AudioRecord
import android.media.MediaRecorder
import io.flutter.embedding.android.FlutterActivity
import io.flutter.embedding.engine.FlutterEngine
import io.flutter.plugin.common.MethodChannel
import java.io.ByteArrayOutputStream
import java.nio.ByteBuffer
import java.nio.ByteOrder

class MainActivity : FlutterActivity() {
    private var recorder: AudioRecord? = null
    private var capture: Thread? = null
    private var audio = ByteArrayOutputStream()
    @Volatile private var recording = false
    private var pendingStartResult: MethodChannel.Result? = null
    private val rate = 16000
    private val maxBytes = rate * 2 * 30
    private val permissionRequest = 201

    override fun configureFlutterEngine(flutterEngine: FlutterEngine) {
        super.configureFlutterEngine(flutterEngine)
        MethodChannel(flutterEngine.dartExecutor.binaryMessenger, "voicefront/recorder")
            .setMethodCallHandler { call, result ->
                when (call.method) {
                    "start" -> startRecording(result)
                    "stop" -> stopRecording(result)
                    else -> result.notImplemented()
                }
            }
    }

    override fun onRequestPermissionsResult(
        requestCode: Int,
        permissions: Array<out String>,
        grantResults: IntArray,
    ) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults)
        if (requestCode != permissionRequest) return
        val result = pendingStartResult ?: return
        pendingStartResult = null
        if (grantResults.isNotEmpty() &&
            grantResults[0] == PackageManager.PERMISSION_GRANTED
        ) {
            startRecordingWithPermission(result)
        } else {
            result.error("permission_denied", "Microphone permission was denied.", null)
        }
    }

    private fun startRecording(result: MethodChannel.Result) {
        if (checkSelfPermission(Manifest.permission.RECORD_AUDIO) != PackageManager.PERMISSION_GRANTED) {
            if (pendingStartResult != null) {
                result.error("busy", "A permission request is already running.", null)
                return
            }
            pendingStartResult = result
            requestPermissions(arrayOf(Manifest.permission.RECORD_AUDIO), permissionRequest)
            return
        }
        startRecordingWithPermission(result)
    }

    private fun startRecordingWithPermission(result: MethodChannel.Result) {
        if (recorder != null) {
            result.error("busy", "A recording is already running.", null)
            return
        }
        val size = AudioRecord.getMinBufferSize(
            rate, AudioFormat.CHANNEL_IN_MONO, AudioFormat.ENCODING_PCM_16BIT
        )
        if (size <= 0) {
            result.error("audio", "Microphone format is unavailable.", null)
            return
        }
        var microphone: AudioRecord? = null
        try {
            val active = AudioRecord(
                MediaRecorder.AudioSource.MIC, rate, AudioFormat.CHANNEL_IN_MONO,
                AudioFormat.ENCODING_PCM_16BIT, size * 2
            )
            microphone = active
            check(active.state == AudioRecord.STATE_INITIALIZED)
            active.startRecording()
            recorder = active
            val bytes = ByteArrayOutputStream()
            audio = bytes
            val buffer = ByteArray(size)
            recording = true
            capture = Thread {
                while (recording && bytes.size() < maxBytes) {
                    val count = active.read(buffer, 0, minOf(buffer.size, maxBytes - bytes.size()))
                    if (count <= 0) break
                    bytes.write(buffer, 0, count)
                }
            }.also { it.start() }
            result.success(null)
        } catch (failure: RuntimeException) {
            microphone?.release()
            recorder = null
            recording = false
            result.error("audio", "Could not start the microphone.", null)
        }
    }

    private fun stopRecording(result: MethodChannel.Result?) {
        val active = recorder
        if (active == null) {
            result?.error("no_recording", "No recording is available.", null)
            return
        }
        recorder = null
        recording = false
        if (active.recordingState == AudioRecord.RECORDSTATE_RECORDING) active.stop()
        val worker = capture
        val bytes = audio
        capture = null
        Thread {
            worker?.join()
            active.release()
            if (result != null) {
                val pcm = bytes.toByteArray()
                runOnUiThread {
                    if (pcm.isEmpty()) result.error("empty", "The recording was empty.", null)
                    else result.success(wave(pcm))
                }
            }
        }.start()
    }

    private fun wave(pcm: ByteArray): ByteArray =
        ByteBuffer.allocate(44 + pcm.size).order(ByteOrder.LITTLE_ENDIAN)
            .put("RIFF".toByteArray()).putInt(36 + pcm.size).put("WAVE".toByteArray())
            .put("fmt ".toByteArray()).putInt(16).putShort(1).putShort(1)
            .putInt(rate).putInt(rate * 2).putShort(2).putShort(16)
            .put("data".toByteArray()).putInt(pcm.size).put(pcm).array()

    override fun onStop() {
        // A late permission grant must not start the mic in the background.
        val pending = pendingStartResult
        pendingStartResult = null
        pending?.error("interrupted", "Recording was interrupted.", null)
        stopRecording(null)
        super.onStop()
    }
}
