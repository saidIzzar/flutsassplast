/// FOMS - Machines Screen
/// نظام إدارة عمليات المصنع - شاشة الآلات
/// 小子: Machine Management Screen

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../core/api_client.dart';
import '../../core/models.dart';
import '../../shared/theme/app_theme.dart';

/// Machines Provider
final machinesProvider = FutureProvider<List<Machine>>((ref) async {
  final dio = ref.watch(dioProvider);
  final response = await dio.get('/machines');
  final data = response.data['items'] as List;
  return data.map((e) => Machine.fromJson(e)).toList();
});

class MachinesScreen extends ConsumerWidget {
  const MachinesScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('الآلات'),
        leading: IconButton(
          icon: const Icon(Icons.arrow_back),
          onPressed: () => Navigator.pop(context),
        ),
      ),
      body: Directionality(
        textDirection: TextDirection.rtl,
        child: MachinesList(),
      ),
    );
  }
}

class MachinesList extends ConsumerWidget {
  const MachinesList({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final machinesAsync = ref.watch(machinesProvider);

    return machinesAsync.when(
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
      data: (machines) {
        if (machines.isEmpty) {
          return const Center(
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                Icon(Icons.precision_manufacturing, size: 64, color: AppTheme.textSecondary),
                SizedBox(height: 16),
                Text('لا توجد آلات', style: TextStyle(color: AppTheme.textSecondary)),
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
          itemCount: machines.length,
          itemBuilder: (context, index) {
            final machine = machines[index];
            return _MachineCard(machine: machine);
          },
        );
      },
    );
  }
}

class _MachineCard extends StatelessWidget {
  final Machine machine;

  const _MachineCard({required this.machine});

  @override
  Widget build(BuildContext context) {
    final statusColor = AppTheme.getStatusColor(machine.status);
    final statusText = AppTheme.getStatusText(machine.status);

    return Card(
      child: InkWell(
        onTap: () => _showMachineDetails(context),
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
                      color: statusColor.withOpacity(0.2),
                      borderRadius: BorderRadius.circular(4),
                    ),
                    child: Text(
                      statusText,
                      style: TextStyle(
                        color: statusColor,
                        fontSize: 12,
                        fontWeight: FontWeight.w600,
                      ),
                    ),
                  ),
                  const Spacer(),
                  Icon(
                    Icons.precision_manufacturing,
                    color: AppTheme.textSecondary,
                    size: 20,
                  ),
                ],
              ),
              const Spacer(),
              Text(
                machine.code ?? machine.name,
                style: const TextStyle(
                  fontSize: 18,
                  fontWeight: FontWeight.bold,
                  color: AppTheme.textPrimary,
                ),
              ),
              const SizedBox(height: 4),
              Text(
                machine.model ?? 'Haitian',
                style: const TextStyle(
                  fontSize: 14,
                  color: AppTheme.textSecondary,
                ),
              ),
              const Spacer(),
              Row(
                children: [
                  _InfoChip(icon: Icons.speed, label: '${machine.tonnage}T'),
                  const SizedBox(width: 12),
                  if (machine.location.isNotEmpty)
                    _InfoChip(icon: Icons.location_on, label: machine.location),
                ],
              ),
            ],
          ),
        ),
      ),
    );
  }

  void _showMachineDetails(BuildContext context) {
    showDialog(
      context: context,
      builder: (context) => AlertDialog(
        title: Text(machine.code ?? machine.name),
        content: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            _DetailRow(label: 'الاسم', value: machine.name),
            _DetailRow(label: 'الموديل', value: machine.model ?? '-'),
            _DetailRow(label: 'الطن', value: '${machine.tonnage} طن'),
            _DetailRow(label: 'الحالة', value: AppTheme.getStatusText(machine.status)),
            _DetailRow(label: 'الموقع', value: machine.location.isEmpty ? '-' : machine.location),
            if (machine.notes != null && machine.notes!.isNotEmpty)
              _DetailRow(label: 'ملاحظات', value: machine.notes!),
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