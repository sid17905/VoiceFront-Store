import 'package:flutter/material.dart';

import '../services/account_manager.dart';
import '../services/copy.dart';

class VoiceFrontDrawer extends StatelessWidget {
  const VoiceFrontDrawer({
    super.key,
    required this.versions,
    required this.copy,
    required this.onOpen,
  });
  final List<StorefrontVersion> versions;
  final VoiceFrontCopy copy;
  final ValueChanged<StorefrontVersion> onOpen;

  @override
  Widget build(BuildContext context) => Drawer(
    child: SafeArea(
      child: ListView(
        children: [
          ListTile(title: Text(copy.text('history'))),
          for (final version in versions)
            ListTile(
              leading: const Icon(Icons.web),
              title: Text(version.spec['shop_name'] as String),
              subtitle: Text(
                version.url == null
                    ? version.id.characters.take(8).toString()
                    : copy.text('published'),
              ),
              onTap: () => onOpen(version),
            ),
        ],
      ),
    ),
  );
}
