/// FOMS - Molds Screen
/// نظام إدارة عمليات المصنع - شاشة القوالب
/// 小子: Mold Management Screen

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../core/api_client.dart';
import '../../core/models.dart';
import '../../shared/theme/app_theme.dart';

/// Molds Provider
final moldsProvider = FutureProvider<List<Mold>>((ref) async {
  final dio = ref.watch(dioProvider);
  final response = await dio.get('/molds');
  final data = response.data['items'] as List;
  return data.map((e) => Mold.fromJson(e)).toList();
});

class MoldsScreen extends ConsumerWidget {
  const MoldsScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('القوالب'),
        leading: IconButton(
          icon: const Icon(Icons.arrow_back),
          onPressed: () => Navigator.pop(context),
        ),
      ),
      body: Directionality(
        textDirection: TextDirection.rtl,
        child: MoldsList(),
      ),
    );
  }
}

class MoldsList extends ConsumerWidget {
  const MoldsList({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final moldsAsync = ref.watch(moldsProvider);

    return moldsAsync.when(
      loading: () => const Center(child: CircularProgressIndicator()),
      error: (error, stack) => Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            const Icon(Icons.error, size: 48, color: AppTheme.errorColor),
            const SizedBox(height: 16),
            Text('Error: $error'),
          ],
        ),
      ),
      data: (molds) {
        if (molds.isEmpty) {
          return const Center(
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                Icon(Icons.view_comfy, size: 64, color: AppTheme.textSecondary),
                SizedBox(height: 16),
                Text('لا توجد قوالب', style: TextStyle(color: AppTheme.textSecondary)),
              ],
            ),
          );
        }

        return GridView.builder(
          padding: const EdgeInsets.all(16),
          gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
            crossAxisCount: 3,
            childAspectRatio: 1.5,
            crossAxisSpacing: 16,
            mainAxisSpacing: 16,
          ),
          itemCount: molds.length,
          itemBuilder: (context, index) {
            final mold = molds[index];
            return _MoldCard(mold: mold);
          },
        );
      },
    );
  }
}

class _MoldCard extends StatelessWidget {
  final Mold mold;

  const _MoldCard({required this.mold});

  Color get _statusColor {
    switch (mold.status) {
      case 'active':
        return AppTheme.successColor;
      case 'in_storage':
        return AppTheme.warningColor;
      case 'in_maintenance':
        return AppTheme.maintenanceColor;
      case 'retired':
        return AppTheme.errorColor;
      default:
        return AppTheme.textSecondary;
    }
  }

  String get _statusText {
    switch (mold.status) {
      case 'active':
        return 'نشط';
      case 'in_storage':
        return 'في التخزين';
      case 'in_maintenance':
        return 'صيانة';
      case 'retired':
        return 'متقاعد';
      default:
        return mold.status;
    }
  }

  @override
  Widget build(BuildContext context) {
    return Card(
      child: InkWell(
        onTap: () => _showMoldDetails(context),
        borderRadius: BorderRadius.circular(12),
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                children: [
                  Container(
                    padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
                    decoration: BoxDecoration(
                      color: _statusColor.withOpacity(0.2),
                      borderRadius: BorderRadius.circular(4),
                    ),
                    child: Text(
                      _statusText,
                      style: TextStyle(
                        color: _statusColor,
                        fontSize: 12,
                        fontWeight: FontWeight.w600,
                      ),
                    ),
                  ),
                  const Spacer(),
                  const Icon(
                    Icons.view_comfy,
                    color: AppTheme.textSecondary,
                    size: 20,
                  ),
                ],
              ),
              const Spacer(),
              Text(
                mold.code,
                style: const TextStyle(
                  fontSize: 18,
                  fontWeight: FontWeight.bold,
                  color: AppTheme.textPrimary,
                ),
              ),
              const SizedBox(height: 4),
              Text(
                mold.name.isNotEmpty ? mold.name : '-',
                style: const TextStyle(
                  fontSize: 14,
                  color: AppTheme.textSecondary,
                ),
              ),
              const Spacer(),
              Row(
                children: [
                  _InfoChip(icon: Icons.layers, label: '${mold.cavities} تجويف'),
                  const SizedBox(width: 12),
                  _InfoChip(icon: Icons.speed, label: '${mold.requiredTonnage}T'),
                ],
              ),
            ],
          ),
        ),
      ),
    );
  }

  void _showMoldDetails(BuildContext context) {
    showDialog(
      context: context,
      builder: (context) => AlertDialog(
        title: Text(mold.code),
        content: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            _DetailRow(label: 'الاسم', value: mold.name.isEmpty ? '-' : mold.name),
            _DetailRow(label: 'المادة', value: mold.material.isEmpty ? '-' : mold.material),
            _DetailRow(label: 'التجاويف', value: '${mold.cavities}'),
            _DetailRow(label: 'الطن المطلوب', value: '${mold.requiredTonnage} طن'),
            _DetailRow(label: 'الحالة', value: _statusText),
            _DetailRow(label: 'إجمالي الدورات', value: '${mold.totalCycles}'),
            if (mold.lastUsed != null)
              _DetailRow(label: 'آخر استخدام', value: mold.lastUsed!),
          ],
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context),
            child: const Text('إغلاق'),
          ),
        ],
      ),
    );
  }
}

class _InfoChip extends StatelessWidget {
  final IconData icon;
  final String label;

  const _InfoChip({required this.icon, required this.label});

  @override
  Widget build(BuildContext context) {
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        Icon(icon, size: 14, color: AppTheme.textSecondary),
        const SizedBox(width: 4),
        Text(
          label,
          style: const TextStyle(
            fontSize: 12,
            color: AppTheme.textSecondary,
          ),
        ),
      ],
    );
  }
}

class _DetailRow extends StatelessWidget {
  final String label;
  final String value;

  const _DetailRow({required this.label, required this.value});

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 4),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          SizedBox(
            width: 80,
            child: Text(
              label,
              style: const TextStyle(
                fontWeight: FontWeight.w600,
                color: AppTheme.textSecondary,
              ),
            ),
          ),
          Expanded(
            child: Text(
              value,
              style: const TextStyle(color: AppTheme.textPrimary),
            ),
          ),
        ],
      ),
    );
  }
}