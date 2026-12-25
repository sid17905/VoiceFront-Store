import 'dart:convert';

import 'package:flutter/material.dart';

import '../services/copy.dart';
import 'chat_screen.dart' show languages;

class DraftEdit {
  const DraftEdit(this.spec, this.locale, this.generate);
  final Map<String, dynamic> spec;
  final String locale;
  final bool generate;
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
  final _form = GlobalKey<FormState>();
  late final Map<String, dynamic> _spec;
  late final List<Map<String, dynamic>> _products;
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
    _location = _spec['location'] as Map<String, dynamic>? ?? {};
    _contact = _spec['contact'] as Map<String, dynamic>? ?? {};
    _hours = (_spec['hours'] as List? ?? []).join('\n');
    _locale = languages.containsKey(widget.locale) ? widget.locale : 'en';
  }

  void _submit(bool generate) {
    if (generate && !_form.currentState!.validate()) return;
    final products = _products
        .where((item) => (item['name'] as String? ?? '').trim().isNotEmpty)
        .toList();
    _spec['products'] = products;
    _spec['hours'] = _hours
        .split('\n')
        .map((line) => line.trim())
        .where((line) => line.isNotEmpty)
        .toList();
    _spec['location'] = _location;
    _spec['contact'] = _contact;
    Navigator.pop(context, DraftEdit(_spec, _locale, generate));
  }

  TextFormField _field(
    String label,
    Object? value,
    ValueChanged<String> onChanged, {
    bool required = false,
    int maxLines = 1,
    TextInputType? keyboard,
    Key? key,
  }) => TextFormField(
    key: key,
    initialValue: value?.toString() ?? '',
    maxLines: maxLines,
    keyboardType: keyboard,
    decoration: InputDecoration(labelText: copy.text(label)),
    onChanged: (value) => onChanged(value.trim()),
    validator: required
        ? (value) =>
              value == null || value.trim().isEmpty ? copy.text(label) : null
        : null,
  );

  String _issueLabel(String issue) {
    if (issue.contains('.price')) return copy.text('price');
    final field = issue.split('.').first;
    return switch (field) {
      'shop_name' ||
      'category' ||
      'description' ||
      'products' ||
      'hours' ||
      'location' ||
      'contact' => copy.text(field),
      _ => copy.text('review'),
    };
  }

  String _number(String value) => String.fromCharCodes(
    value.runes.map(
      (code) => code >= 0x966 && code <= 0x96f ? code - 0x966 + 0x30 : code,
    ),
  );

  @override
  Widget build(BuildContext context) {
    final category = categories.contains(_spec['category'])
        ? _spec['category'] as String
        : 'services';
    return Scaffold(
      appBar: AppBar(title: Text(copy.text('review'))),
      body: Form(
        key: _form,
        child: ListView(
          padding: const EdgeInsets.all(16),
          children: [
            if (widget.issues.isNotEmpty)
              Text(
                '${copy.text('issues')}\n${widget.issues.map(_issueLabel).toSet().join(', ')}',
              ),
            _field(
              'shop_name',
              _spec['shop_name'],
              (value) => _spec['shop_name'] = value,
              required: true,
            ),
            _field(
              'description',
              _spec['description'],
              (value) => _spec['description'] = value,
              maxLines: 2,
            ),
            DropdownButtonFormField<String>(
              initialValue: category,
              decoration: InputDecoration(labelText: copy.text('category')),
              items: categories
                  .map(
                    (item) => DropdownMenuItem(
                      value: item,
                      child: Text(copy.text(item)),
                    ),
                  )
                  .toList(),
              onChanged: (value) => setState(() => _spec['category'] = value),
            ),
            DropdownButtonFormField<String>(
              initialValue: _locale,
              decoration: InputDecoration(labelText: copy.text('locale')),
              items: languages.entries
                  .map(
                    (item) => DropdownMenuItem(
                      value: item.key,
                      child: Text(item.value),
                    ),
                  )
                  .toList(),
              onChanged: (value) => setState(() => _locale = value!),
            ),
            const SizedBox(height: 16),
            Text(
              copy.text('products'),
              style: Theme.of(context).textTheme.titleMedium,
            ),
            for (final item in _products)
              Card(
                key: ObjectKey(item),
                child: Padding(
                  padding: const EdgeInsets.all(12),
                  child: Column(
                    children: [
                      Row(
                        children: [
                          Expanded(
                            child: _field(
                              'product',
                              item['name'],
                              (value) => item['name'] = value,
                            ),
                          ),
                          IconButton(
                            tooltip: copy.text('remove'),
                            icon: const Icon(Icons.remove_circle_outline),
                            onPressed: () =>
                                setState(() => _products.remove(item)),
                          ),
                        ],
                      ),
                      Row(
                        children: [
                          Expanded(
                            child: _field(
                              'price',
                              item['price'],
                              (value) {
                                final normalized = _number(value);
                                item['price'] = value.isEmpty
                                    ? null
                                    : num.tryParse(normalized) ?? value;
                              },
                              keyboard: const TextInputType.numberWithOptions(
                                decimal: true,
                              ),
                            ),
                          ),
                          const SizedBox(width: 12),
                          Expanded(
                            child: _field(
                              'currency',
                              item['currency'] ?? 'INR',
                              (value) => item['currency'] = value.toUpperCase(),
                            ),
                          ),
                        ],
                      ),
                    ],
                  ),
                ),
              ),
            Align(
              alignment: Alignment.centerLeft,
              child: TextButton.icon(
                icon: const Icon(Icons.add),
                label: Text(copy.text('add')),
                onPressed: () => setState(
                  () => _products.add({'name': '', 'currency': 'INR'}),
                ),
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
            const SizedBox(height: 20),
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
      ),
    );
  }
}
