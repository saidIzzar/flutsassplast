/// FOMS - Storage Screen
/// نظام إدارة عمليات المصنع - شاشة التخزين
/// 小子: Storage Management Screen (Rayouns & Boxes)

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../core/api_client.dart';
import '../../core/models.dart';
import '../../shared/theme/app_theme.dart';

/// Rayouns Provider
final rayounsProvider = FutureProvider<List<Rayoun>>((ref) async {
  final dio = ref.watch(dioProvider);
  final response = await dio.get('/storage/rayouns');
  final data = response.data as List;
  return data.map((e) => Rayoun.fromJson(e)).toList();
});

class StorageScreen extends ConsumerWidget {
  const StorageScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('التخزين'),
        leading: IconButton(
          icon: const Icon(Icons.arrow_back),
          onPressed: () => Navigator.pop(context),
        ),
      ),
      body: Directionality(
        textDirection: TextDirection.rtl,
        child: StorageContent(),
      ),
    );
  }
}

class StorageContent extends ConsumerWidget {
  const StorageContent({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final rayounsAsync = ref.watch(rayounsProvider);

    return rayounsAsync.when(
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
      data: (rayouns) {
        if (rayouns.isEmpty) {
          return const Center(
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                Icon(Icons.warehouse, size: 64, color: AppTheme.textSecondary),
                SizedBox(height: 16),
                Text('لا توجد مناطق تخزين', style: TextStyle(color: AppTheme.textSecondary)),
                SizedBox(height: 8),
                Text(
                  'أضف منطقة تخزين من لوحة التحكم',
                  style: TextStyle(color: AppTheme.textSecondary, fontSize: 12),
                ),
              ],
            ),
          );
        }

        return ListView.builder(
          padding: const EdgeInsets.all(16),
          itemCount: rayouns.length,
          itemBuilder: (context, index) {
            final rayoun = rayouns[index];
            return _RayounCard(rayoun: rayoun);
          },
        );
      },
    );
  }
}

class _RayounCard extends StatelessWidget {
  final Rayoun rayoun;

  const _RayounCard({required this.rayoun});

  @override
  Widget build(BuildContext context) {
    final usagePercent = rayoun.capacity > 0
        ? (rayoun.currentCount / rayoun.capacity * 100)
        : 0.0;

    return Card(
      margin: const EdgeInsets.only(bottom: 16),
      child: ExpansionTile(
        title: Row(
          children: [
            Container(
              width: 48,
              height: 48,
              decoration: BoxDecoration(
                color: AppTheme.primaryColor.withOpacity(0.2),
                borderRadius: BorderRadius.circular(8),
              ),
              child: Center(
                child: Text(
                  rayoun.name,
                  style: const TextStyle(
                    fontSize: 20,
                    fontWeight: FontWeight.bold,
                    color: AppTheme.primaryColor,
                  ),
                ),
              ),
            ),
            const SizedBox(width: 16),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    rayoun.code,
                    style: const TextStyle(
                      fontSize: 18,
                      fontWeight: FontWeight.w600,
                      color: AppTheme.textPrimary,
                    ),
                  ),
                  const SizedBox(height: 4),
                  Text(
                    '${rayoun.currentCount} / ${rayoun.capacity} صندوق',
                    style: const TextStyle(
                      fontSize: 14,
                      color: AppTheme.textSecondary,
                    ),
                  ),
                ],
              ),
            ),
            Text(
              '${usagePercent.toStringAsFixed(0)}%',
              style: TextStyle(
                fontSize: 16,
                fontWeight: FontWeight.w600,
                color: usagePercent > 80
                    ? AppTheme.errorColor
                    : usagePercent > 50
                        ? AppTheme.warningColor
                        : AppTheme.successColor,
              ),
            ),
          ],
        ),
        children: [
          Padding(
            padding: const EdgeInsets.all(16),
            child: Column(
              children: [
                // Progress bar
                ClipRRect(
                  borderRadius: BorderRadius.circular(4),
                  child: LinearProgressIndicator(
                    value: usagePercent / 100,
                    backgroundColor: AppTheme.surfaceColor,
                    valueColor: AlwaysStoppedAnimation(
                      usagePercent > 80
                          ? AppTheme.errorColor
                          : usagePercent > 50
                              ? AppTheme.warningColor
                              : AppTheme.successColor,
                    ),
                    minHeight: 8,
                  ),
                ),
                const SizedBox(height: 16),
                Row(
                  children: [
                    _StorageStat(
                      icon: Icons.check_box,
                      label: 'متاح',
                      value: '${rayoun.capacity - rayoun.currentCount}',
                      color: AppTheme.successColor,
                    ),
                    const SizedBox(width: 16),
                    _StorageStat(
                      icon: Icons.inventory_2,
                      label: 'مستخدم',
                      value: '${rayoun.currentCount}',
                      color: AppTheme.warningColor,
                    ),
                    const SizedBox(width: 16),
                    _StorageStat(
                      icon: Icons.all_inbox,
                      label: 'الإجمالي',
                      value: '${rayoun.capacity}',
                      color: AppTheme.primaryColor,
                    ),
                  ],
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}

class _StorageStat extends StatelessWidget {
  final IconData icon;
  final String label;
  final String value;
  final Color color;

  const _StorageStat({
    required this.icon,
    required this.label,
    required this.value,
    required this.color,
  });

  @override
  Widget build(BuildContext context) {
    return Expanded(
      child: Container(
        padding: const EdgeInsets.all(12),
        decoration: BoxDecoration(
          color: color.withOpacity(0.1),
          borderRadius: BorderRadius.circular(8),
        ),
        child: Column(
          children: [
            Icon(icon, color: color, size: 24),
            const SizedBox(height: 8),
            Text(
              value,
              style: TextStyle(
                fontSize: 18,
                fontWeight: FontWeight.bold,
                color: color,
              ),
            ),
            Text(
              label,
              style: const TextStyle(
                fontSize: 12,
                color: AppTheme.textSecondary,
              ),
            ),
          ],
        ),
      ),
    );
  }
}