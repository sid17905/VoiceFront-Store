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
    final url = widget.version.url;
    final showPublish =
        widget.onPublish != null && (_publishing || widget.version.canPublish);
    return Scaffold(
      appBar: AppBar(title: Text(widget.version.spec['shop_name'] as String)),
      body: SafeArea(
        top: false,
        child: controller == null
            ? Center(
                child: SingleChildScrollView(
                  padding: const EdgeInsets.all(16),
                  child: Semantics(
                    container: true,
                    liveRegion: true,
                    child: _unavailable
                        ? Text(copy.text('previewUnavailable'))
                        : CircularProgressIndicator(
                            semanticsLabel: copy.text('render'),
                          ),
                  ),
                ),
              )
            : PreviewViewport(
                copy: copy,
                footer: url == null && !showPublish
                    ? null
                    : Column(
                        mainAxisSize: MainAxisSize.min,
                        children: [
                          if (url != null) SelectionArea(child: Text(url)),
                          if (showPublish)
                            FilledButton(
                              onPressed: _publishing ? null : _publish,
                              child: _publishing
                                  ? SizedBox.square(
                                      dimension: 18,
                                      child: CircularProgressIndicator(
                                        semanticsLabel: copy.text('publish'),
                                        strokeWidth: 2,
                                      ),
                                    )
                                  : Text(copy.text('publish')),
                            ),
                        ],
                      ),
                child: WebViewWidget(controller: controller),
              ),
      ),
    );
  }
}

/// The controls and page sizing are independent of the native WebView.
class PreviewViewport extends StatefulWidget {
  const PreviewViewport({
    super.key,
    required this.copy,
    required this.child,
    this.footer,
  });

  final VoiceFrontCopy copy;
  final Widget child;
  final Widget? footer;

  @override
  State<PreviewViewport> createState() => _PreviewViewportState();
}

class _PreviewViewportState extends State<PreviewViewport> {
  bool _desktop = false;

  @override
  Widget build(BuildContext context) => LayoutBuilder(
    builder: (context, bounds) => Column(
      children: [
        ConstrainedBox(
          constraints: BoxConstraints(maxHeight: bounds.maxHeight * .4),
          child: SingleChildScrollView(
            primary: false,
            child: Wrap(
              alignment: WrapAlignment.center,
              spacing: 8,
              children: [
                for (final desktop in [false, true])
                  ChoiceChip(
                    label: Text(
                      widget.copy.text(desktop ? 'desktop' : 'mobile'),
                    ),
                    selected: _desktop == desktop,
                    onSelected: (_) => setState(() => _desktop = desktop),
                  ),
              ],
            ),
          ),
        ),
        Expanded(
          child: SingleChildScrollView(
            scrollDirection: Axis.horizontal,
            child: SizedBox(
              width: _desktop ? 1024 : bounds.maxWidth,
              child: widget.child,
            ),
          ),
        ),
        if (widget.footer != null)
          ConstrainedBox(
            constraints: BoxConstraints(maxHeight: bounds.maxHeight * .4),
            child: SingleChildScrollView(
              primary: false,
              padding: const EdgeInsets.all(8),
              child: widget.footer,
            ),
          ),
      ],
    ),
  );
}
