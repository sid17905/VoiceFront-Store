import 'dart:convert';

import 'package:flutter/material.dart';

import '../services/copy.dart';
import 'chat_screen.dart' show languages;

class DraftEdit {
  const DraftEdit(this.spec, this.locale, this.generate, this.issues);
  final Map<String, dynamic> spec;
  final String locale;
  final bool generate;
  final List<String> issues;
}

class DraftScreen extends StatefulWidget {
  const DraftScreen({
    super.key,
    required this.spec,
    required this.locale,
    required this.copy,
    required this.issues,
  });

  final Map<String, dynamic> spec;
  final String locale;
  final VoiceFrontCopy copy;
  final List<String> issues;

  @override
  State<DraftScreen> createState() => _DraftScreenState();
}

class _DraftScreenState extends State<DraftScreen> {
  static const categories = [
    'food',
    'apparel',
    'electronics',
    'pharmacy',
    'services',
  ];
  bool _showErrors = false;
  late final Map<String, dynamic> _spec;
  late final List<Map<String, dynamic>> _products;
  late final List<Map<String, dynamic>> _originalRows;
  late final Map<String, dynamic> _location;
  late final Map<String, dynamic> _contact;
  late String _locale;
  String _hours = '';

  VoiceFrontCopy get copy => widget.copy;

  @override
  void initState() {
    super.initState();
    _spec = jsonDecode(jsonEncode(widget.spec)) as Map<String, dynamic>;
    _products = (_spec['products'] as List? ?? []).cast<Map<String, dynamic>>();
    _originalRows = _products.toList(growable: false);
    _location = _spec['location'] as Map<String, dynamic>? ?? {};
    _contact = _spec['contact'] as Map<String, dynamic>? ?? {};
    _hours = (_spec['hours'] as List? ?? []).join('\n');
    _locale = languages.containsKey(widget.locale) ? widget.locale : 'en';
  }

  String _itemLabel(int index) => '${copy.text('item')} ${index + 1}';

  // ListView disposes off-screen fields, so validate the complete draft.
  String? get _validationError {
    if ((_spec['shop_name'] as String? ?? '').trim().isEmpty) {
      return copy.text('nameRequired');
    }
    if (!categories.contains(_spec['category'])) {
      return copy.text('categoryRequired');
    }
    final unnamed = _products.indexWhere(
      (item) => (item['name'] as String? ?? '').trim().isEmpty,
    );
    if (unnamed != -1) {
      return '${_itemLabel(unnamed)} · ${copy.text('itemNameRequired')}';
    }
    return null;
  }

  void _submit(bool generate) {
    if (generate && _validationError != null) {
      setState(() => _showErrors = true);
      return;
    }
    _spec['products'] = _products;
    _spec['hours'] = _hours
        .split('\n')
        .map((line) => line.trim())
        .where((line) => line.isNotEmpty)
        .toList();
    _spec['location'] = _location;
    _spec['contact'] = _contact;
    Navigator.pop(
      context,
      DraftEdit(_spec, _locale, generate, _remainingIssues),
    );
  }

  List<String> get _remainingIssues =>
      widget.issues.map(_remainingIssue).whereType<String>().toList();

  // Only an edit to the flagged value resolves its warning. Keep broader
  // catalog warnings and follow individual products across row removal.
  String? _remainingIssue(String issue) {
    final fields = _issuePath(issue);
    var before = widget.spec;
    var after = _spec;
    if (fields.length == 3 && fields.first == 'products') {
      final index = int.tryParse(fields[1]);
      if (index == null || index < 0 || index >= _originalRows.length) {
        return issue;
      }
      after = _originalRows[index];
      final newIndex = _products.indexOf(after);
      if (newIndex == -1) return null;
      before = widget.spec['products'][index] as Map<String, dynamic>;
      if (index != newIndex) issue = 'products.$newIndex.${fields.last}';
    } else if (fields.length == 2 &&
        (fields.first == 'contact' || fields.first == 'location')) {
      before = widget.spec[fields.first] as Map<String, dynamic>? ?? {};
      after = fields.first == 'contact' ? _contact : _location;
    } else if (fields.length != 1) {
      return issue;
    }
    final value = after[fields.last];
    if (value != before[fields.last] &&
        (value is num || value is String && value.trim().isNotEmpty)) {
      return null;
    }
    return issue;
  }

  TextFormField _field(
    String label,
    Object? value,
    ValueChanged<String> onChanged, {
    int maxLines = 1,
    TextInputType? keyboard,
    String? itemLabel,
  }) => TextFormField(
    key: ValueKey(label),
    initialValue: value?.toString() ?? '',
    maxLines: maxLines,
    keyboardType: keyboard,
    decoration: InputDecoration(
      label: Text(
        copy.text(label),
        overflow: TextOverflow.ellipsis,
        semanticsLabel: itemLabel == null
            ? null
            : '$itemLabel · ${copy.text(label)}',
      ),
    ),
    onChanged: (value) {
      onChanged(value.trim());
      if (_showErrors && (label == 'shop_name' || label == 'product')) {
        setState(() {});
      }
    },
  );

  List<String> _issuePath(String issue) =>
      issue.replaceAll('[', '.').replaceAll(']', '').split('.');

  String _issueLabel(String issue) {
    final fields = _issuePath(issue);
    if (fields.first == 'products' && fields.length > 1) {
      final index = int.tryParse(fields[1]);
      final label = switch (fields.last) {
        'price' || 'currency' || 'description' => copy.text(fields.last),
        _ => copy.text('product'),
      };
      return index == null ? label : '${_itemLabel(index)} · $label';
    }
    return switch (fields.last) {
      'shop_name' ||
      'category' ||
      'description' ||
      'products' ||
      'hours' ||
      'location' ||
      'city' ||
      'state' ||
      'pincode' ||
      'phone' ||
      'whatsapp' ||
      'email' ||
      'instagram' ||
      'contact' => copy.text(fields.last),
      'address' => copy.text('location'),
      'llm' => copy.text('fallback'),
      _ => copy.text('review'),
    };
  }

  String _number(String value) => String.fromCharCodes(
    value.runes.map(
      (code) => code >= 0x966 && code <= 0x96f ? code - 0x966 + 0x30 : code,
    ),
  );

  // Accept Western and Indian grouping without treating ambiguous text
  // prices (e.g. "10,50" or "Market rate") as a different amount.
  static final _groupedPrice = RegExp(
    r'^(?:\d{1,3}(?:,\d{3})+|\d{1,2}(?:,\d{2})+,\d{3})(?:\.\d+)?$',
  );

  @override
  Widget build(BuildContext context) {
    final error = _showErrors ? _validationError : null;
    return Scaffold(
      appBar: AppBar(title: Text(copy.text('review'))),
      body: SafeArea(
        top: false,
        child: LayoutBuilder(
          builder: (context, bounds) => Column(
            children: [
              Expanded(child: _fields()),
              // Let long validation messages and actions scroll independently
              // so the focused field stays reachable above the keyboard.
              ConstrainedBox(
                constraints: BoxConstraints(maxHeight: bounds.maxHeight / 2),
                child: _actions(error),
              ),
            ],
          ),
        ),
      ),
    );
  }

  Widget _fields() {
    final issues = _remainingIssues;
    final category = categories.contains(_spec['category'])
        ? _spec['category'] as String
        : null;
    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        if (issues.isNotEmpty)
          Text(
            '${copy.text('issues')}\n${issues.map(_issueLabel).toSet().join(', ')}',
          ),
        _field(
          'shop_name',
          _spec['shop_name'],
          (value) => _spec['shop_name'] = value,
        ),
        _field(
          'description',
          _spec['description'],
          (value) => _spec['description'] = value,
          maxLines: 2,
        ),
        DropdownButtonFormField<String>(
          isExpanded: true,
          isDense: false,
          initialValue: category,
          decoration: InputDecoration(labelText: copy.text('category')),
          items: categories
              .map(
                (item) =>
                    DropdownMenuItem(value: item, child: Text(copy.text(item))),
              )
              .toList(),
          onChanged: (value) => setState(() => _spec['category'] = value),
        ),
        DropdownButtonFormField<String>(
          isExpanded: true,
          isDense: false,
          initialValue: _locale,
          decoration: InputDecoration(labelText: copy.text('locale')),
          items: languages.entries
              .map(
                (item) =>
                    DropdownMenuItem(value: item.key, child: Text(item.value)),
              )
              .toList(),
          onChanged: (value) => setState(() => _locale = value!),
        ),
        const SizedBox(height: 16),
        Text(
          copy.text('products'),
          style: Theme.of(context).textTheme.titleMedium,
        ),
        for (final (index, item) in _products.indexed)
          _productCard(index, item),
        Align(
          alignment: Alignment.centerLeft,
          child: TextButton.icon(
            icon: const Icon(Icons.add),
            label: Text(copy.text('add')),
            onPressed: () =>
                setState(() => _products.add({'name': '', 'currency': 'INR'})),
          ),
        ),
        _field('hours', _hours, (value) => _hours = value, maxLines: 3),
        for (final field in ['address', 'city', 'state', 'pincode'])
          _field(
            field == 'address' ? 'location' : field,
            _location[field],
            (value) => _location[field] = value,
          ),
        for (final field in ['phone', 'whatsapp', 'email', 'instagram'])
          _field(
            field,
            _contact[field],
            (value) => _contact[field] = value,
            keyboard: field == 'phone' || field == 'whatsapp'
                ? TextInputType.phone
                : null,
          ),
      ],
    );
  }

  Widget _productCard(int index, Map<String, dynamic> item) {
    final label = _itemLabel(index);
    final price = _field(
      'price',
      item['price'],
      (value) {
        final normalized = _number(value);
        final number = num.tryParse(
          _groupedPrice.hasMatch(normalized)
              ? normalized.replaceAll(',', '')
              : normalized,
        );
        item['price'] = value.isEmpty
            ? null
            : number != null && number.isFinite
            ? number
            : value;
      },
      itemLabel: label,
      keyboard: const TextInputType.numberWithOptions(decimal: true),
    );
    final currency = _field(
      'currency',
      item['currency'] ?? 'INR',
      (value) => item['currency'] = value.toUpperCase(),
      itemLabel: label,
    );
    return Card(
      key: ObjectKey(item),
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Column(
          children: [
            Row(
              children: [
                ExcludeSemantics(child: Text('${index + 1}. ')),
                Expanded(
                  child: _field(
                    'product',
                    item['name'],
                    (value) => item['name'] = value,
                    itemLabel: label,
                  ),
                ),
                Tooltip(
                  message: copy.text('remove'),
                  excludeFromSemantics: true,
                  child: IconButton(
                    icon: Icon(
                      Icons.remove_circle_outline,
                      semanticLabel: '$label · ${copy.text('remove')}',
                    ),
                    onPressed: () => setState(() => _products.remove(item)),
                  ),
                ),
              ],
            ),
            LayoutBuilder(
              builder: (context, bounds) {
                final halfWidth = (bounds.maxWidth - 12) / 2;
                if (halfWidth <
                    MediaQuery.textScalerOf(context).scale(16) * 8) {
                  return Column(children: [price, currency]);
                }
                return Row(
                  children: [
                    Expanded(child: price),
                    const SizedBox(width: 12),
                    Expanded(child: currency),
                  ],
                );
              },
            ),
          ],
        ),
      ),
    );
  }

  Widget _actions(String? error) => SingleChildScrollView(
    primary: false,
    padding: const EdgeInsets.all(12),
    child: Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        if (error != null)
          Semantics(
            container: true,
            liveRegion: true,
            child: Text(
              error,
              style: TextStyle(color: Theme.of(context).colorScheme.error),
            ),
          ),
        Wrap(
          spacing: 8,
          runSpacing: 8,
          children: [
            OutlinedButton(
              onPressed: () => _submit(false),
              child: Text(copy.text('save')),
            ),
            FilledButton(
              onPressed: () => _submit(true),
              child: Text(copy.text('generate')),
            ),
          ],
        ),
      ],
    ),
  );
}
