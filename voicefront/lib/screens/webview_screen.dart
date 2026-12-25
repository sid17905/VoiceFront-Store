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

  @override
  State<StorefrontPreviewScreen> createState() =>
      _StorefrontPreviewScreenState();
}

class _StorefrontPreviewScreenState extends State<StorefrontPreviewScreen> {
  late final WebViewController _controller;
  bool _desktop = false;
  bool _publishing = false;

  @override
  void initState() {
    super.initState();
    _controller = WebViewController()
      ..setJavaScriptMode(JavaScriptMode.disabled)
      ..setNavigationDelegate(
        NavigationDelegate(
          onNavigationRequest: (request) {
            final uri = Uri.tryParse(request.url);
            if (uri == null) return NavigationDecision.prevent;
            if (const {'about', 'data', 'https'}.contains(uri.scheme)) {
              return NavigationDecision.navigate;
            }
            return NavigationDecision.prevent;
          },
        ),
      )
      ..loadHtmlString(widget.version.html);
  }

  Future<void> _publish() async {
    final publish = widget.onPublish;
    if (publish == null) return;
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
    return Scaffold(
      appBar: AppBar(title: Text(widget.version.spec['shop_name'] as String)),
      body: SafeArea(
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
                    child: WebViewWidget(controller: _controller),
                  ),
                ),
              ),
            ),
            if (widget.version.url != null)
              Padding(
                padding: const EdgeInsets.all(8),
                child: SelectableText(widget.version.url!),
              ),
            if (widget.onPublish != null)
              Padding(
                padding: const EdgeInsets.all(8),
                child: FilledButton(
                  onPressed: _publishing ? null : _publish,
                  child: _publishing
                      ? const SizedBox.square(
                          dimension: 18,
                          child: CircularProgressIndicator(strokeWidth: 2),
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
