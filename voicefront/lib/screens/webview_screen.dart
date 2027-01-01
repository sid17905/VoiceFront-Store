import 'package:flutter/material.dart';
import 'package:webview_flutter/webview_flutter.dart';

import '../services/account_manager.dart';
import '../services/copy.dart';

class StorefrontPreviewScreen extends StatefulWidget {
  const StorefrontPreviewScreen({
    super.key,
    required this.version,
    required this.copy,
    this.onPublish,
  });
  final StorefrontVersion version;
  final VoiceFrontCopy copy;
  final Future<String?> Function()? onPublish;

  static bool allowsNavigation(String url) {
    final uri = Uri.tryParse(url);
    if (uri == null) return false;
    // loadHtmlString uses about:blank, including same-page section links.
    return uri.removeFragment().toString() == 'about:blank' ||
        (uri.scheme == 'https' && uri.host.isNotEmpty && uri.userInfo.isEmpty);
  }

  @override
  State<StorefrontPreviewScreen> createState() =>
      _StorefrontPreviewScreenState();
}

class _StorefrontPreviewScreenState extends State<StorefrontPreviewScreen> {
  WebViewController? _controller;
  bool _unavailable = false;
  bool _desktop = false;
  bool _publishing = false;

  @override
  void initState() {
    super.initState();
    _unavailable = WebViewPlatform.instance == null;
    if (!_unavailable) _loadPreview();
  }

  Future<void> _loadPreview() async {
    try {
      final controller = WebViewController();
      await controller.setJavaScriptMode(JavaScriptMode.disabled);
      await controller.setNavigationDelegate(
        NavigationDelegate(
          onNavigationRequest: (request) =>
              StorefrontPreviewScreen.allowsNavigation(request.url)
              ? NavigationDecision.navigate
              : NavigationDecision.prevent,
        ),
      );
      if (!mounted) return;
      await controller.loadHtmlString(widget.version.html);
      if (mounted) setState(() => _controller = controller);
    } catch (_) {
      if (mounted) setState(() => _unavailable = true);
    }
  }

  Future<void> _publish() async {
    final publish = widget.onPublish;
    if (publish == null || _publishing || !widget.version.canPublish) return;
    setState(() => _publishing = true);
    try {
      await publish();
    } finally {
      if (mounted) setState(() => _publishing = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final copy = widget.copy;
    final controller = _controller;
    return Scaffold(
      appBar: AppBar(title: Text(widget.version.spec['shop_name'] as String)),
      body: controller == null
          ? Center(
              child: _unavailable
                  ? Text(copy.text('previewUnavailable'))
                  : const CircularProgressIndicator(),
            )
          : SafeArea(
              child: Column(
                children: [
                  Row(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      TextButton(
                        onPressed: () => setState(() => _desktop = false),
                        child: Text(copy.text('mobile')),
                      ),
                      TextButton(
                        onPressed: () => setState(() => _desktop = true),
                        child: Text(copy.text('desktop')),
                      ),
                    ],
                  ),
                  Expanded(
                    child: LayoutBuilder(
                      builder: (context, constraints) => SingleChildScrollView(
                        scrollDirection: Axis.horizontal,
                        child: SizedBox(
                          width: _desktop ? 1024 : constraints.maxWidth,
                          height: constraints.maxHeight,
                          child: WebViewWidget(controller: controller),
                        ),
                      ),
                    ),
                  ),
                  if (widget.version.url != null)
                    Padding(
                      padding: const EdgeInsets.all(8),
                      child: SelectableText(widget.version.url!),
                    ),
                  if (widget.onPublish != null &&
                      (_publishing || widget.version.canPublish))
                    Padding(
                      padding: const EdgeInsets.all(8),
                      child: FilledButton(
                        onPressed: _publishing ? null : _publish,
                        child: _publishing
                            ? const SizedBox.square(
                                dimension: 18,
                                child: CircularProgressIndicator(
                                  strokeWidth: 2,
                                ),
                              )
                            : Text(copy.text('publish')),
                      ),
                    ),
                ],
              ),
            ),
    );
  }
}
