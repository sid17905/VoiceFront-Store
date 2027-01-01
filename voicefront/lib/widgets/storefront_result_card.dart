import 'package:flutter/material.dart';

import '../services/account_manager.dart';
import '../services/copy.dart';

class StorefrontResultCard extends StatelessWidget {
  const StorefrontResultCard({
    super.key,
    required this.version,
    required this.copy,
    this.onPreview,
    this.onEdit,
    this.onAudit,
    this.onRepair,
    this.onPublish,
  });
  final StorefrontVersion version;
  final VoiceFrontCopy copy;
  final VoidCallback? onPreview, onEdit, onAudit, onRepair, onPublish;

  @override
  Widget build(BuildContext context) {
    final report = version.report;
    final status = version.auditing
        ? 'auditing'
        : version.auditFailed
        ? 'unavailable'
        : report == null
        ? 'pending'
        : version.passed
        ? 'passed'
        : 'failed';
    final rawFindings = report?['violations'];
    final findings = rawFindings is List
        ? rawFindings
              .whereType<Map>()
              .map((item) => item['rule_id'])
              .whereType<String>()
              .toSet()
        : <String>{};
    return Card(
      key: ValueKey(version.id),
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              version.spec['shop_name'] as String,
              style: Theme.of(context).textTheme.titleLarge,
            ),
            Text(version.id, style: Theme.of(context).textTheme.bodySmall),
            Semantics(liveRegion: true, child: Text(copy.text(status))),
            if (findings.isNotEmpty)
              ExpansionTile(
                tilePadding: EdgeInsets.zero,
                title: Text('${copy.text('findings')} (${findings.length})'),
                children: findings
                    .map((id) => ListTile(title: Text(id)))
                    .toList(),
              ),
            if (version.url != null)
              Semantics(
                container: true,
                child: SelectionArea(child: Text(version.url!)),
              ),
            const SizedBox(height: 8),
            Wrap(
              spacing: 8,
              runSpacing: 4,
              children: [
                OutlinedButton(
                  onPressed: onPreview,
                  child: Text(copy.text('preview')),
                ),
                TextButton(onPressed: onEdit, child: Text(copy.text('edit'))),
                if (!version.busy && (version.auditFailed || report == null))
                  TextButton(
                    onPressed: onAudit,
                    child: Text(copy.text('audit')),
                  ),
                if (!version.busy && findings.isNotEmpty)
                  TextButton(
                    onPressed: onRepair,
                    child: Text(copy.text('repair')),
                  ),
                FilledButton(
                  onPressed: version.canPublish ? onPublish : null,
                  child: Text(copy.text('publish')),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}
