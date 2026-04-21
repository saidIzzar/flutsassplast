/// FOMS - Production Screen
/// نظام إدارة عمليات المصنع - شاشة الإنتاج
/// 小子: Production Management Screen

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../core/api_client.dart';
import '../../core/models.dart';
import '../../shared/theme/app_theme.dart';

/// Productions Provider
final productionsProvider = FutureProvider<List<Production>>((ref) async {
  final dio = ref.watch(dioProvider);
  final response = await dio.get('/production');
  final data = response.data['items'] as List;
  return data.map((e) => Production.fromJson(e)).toList();
});

/// Machines Provider
final productionMachinesProvider = FutureProvider<List<Machine>>((ref) async {
  final dio = ref.watch(dioProvider);
  final response = await dio.get('/machines');
  final data = response.data['items'] as List;
  return data.map((e) => Machine.fromJson(e)).toList();
});

/// Molds Provider
final productionMoldsProvider = FutureProvider<List<Mold>>((ref) async {
  final dio = ref.watch(dioProvider);
  final response = await dio.get('/molds');
  final data = response.data['items'] as List;
  return data.map((e) => Mold.fromJson(e)).toList();
});

class ProductionScreen extends ConsumerWidget {
  const ProductionScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('الإنتاج'),
        leading: IconButton(
          icon: const Icon(Icons.arrow_back),
          onPressed: () => Navigator.pop(context),
        ),
        actions: [
          IconButton(
            icon: const Icon(Icons.add),
            onPressed: () => _showStartProductionDialog(context, ref),
          ),
        ],
      ),
      body: Directionality(
        textDirection: TextDirection.rtl,
        child: ProductionsList(),
      ),
    );
  }

  void _showStartProductionDialog(BuildContext context, WidgetRef ref) {
    showDialog(
      context: context,
      builder: (context) => const StartProductionDialog(),
    );
  }
}

class ProductionsList extends ConsumerWidget {
  const ProductionsList({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final productionsAsync = ref.watch(productionsProvider);

    return productionsAsync.when(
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
      data: (productions) {
        if (productions.isEmpty) {
          return const Center(
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                Icon(Icons.play_arrow, size: 64, color: AppTheme.textSecondary),
                SizedBox(height: 16),
                Text('لا يوجد إنتاج نشط', style: TextStyle(color: AppTheme.textSecondary)),
              ],
            ),
          );
        }

        return ListView.builder(
          padding: const EdgeInsets.all(16),
          itemCount: productions.length,
          itemBuilder: (context, index) {
            final production = productions[index];
            return _ProductionCard(production: production);
          },
        );
      },
    );
  }
}

class _ProductionCard extends StatelessWidget {
  final Production production;

  const _ProductionCard({required this.production});

  Color get _statusColor {
    return production.isRunning ? AppTheme.successColor : AppTheme.textSecondary;
  }

  String get _statusText {
    return production.isRunning ? 'قيد التشغيل' : 'مكتمل';
  }

  @override
  Widget build(BuildContext context) {
    return Card(
      margin: const EdgeInsets.only(bottom: 12),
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
                Text(
                  'آلة #${production.machineId}',
                  style: const TextStyle(
                    fontSize: 14,
                    color: AppTheme.textSecondary,
                  ),
                ),
              ],
            ),
            const SizedBox(height: 12),
            Row(
              children: [
                _InfoItem(
                  icon: Icons.access_time,
                  label: 'وقت البدء',
                  value: _formatTime(production.startTime),
                ),
                const SizedBox(width: 24),
                _InfoItem(
                  icon: Icons.inventory_2,
                  label: 'الإنتاج',
                  value: '${production.quantityProduced}',
                ),
                const SizedBox(width: 24),
                _InfoItem(
                  icon: Icons.warning,
                  label: 'المرفوض',
                  value: '${production.quantityRejected}',
                ),
              ],
            ),
            if (production.isRunning) ...[
              const SizedBox(height: 16),
              Row(
                children: [
                  Expanded(
                    child: ElevatedButton.icon(
                      onPressed: () {},
                      icon: const Icon(Icons.stop),
                      label: const Text('إيقاف'),
                      style: ElevatedButton.styleFrom(
                        backgroundColor: AppTheme.errorColor,
                      ),
                    ),
                  ),
                ],
              ),
            ],
          ],
        ),
      ),
    );
  }

  String _formatTime(String time) {
    try {
      final dateTime = DateTime.parse(time);
      return '${dateTime.day}/${dateTime.month} ${dateTime.hour}:${dateTime.minute.toString().padLeft(2, '0')}';
    } catch (e) {
      return time;
    }
  }
}

class _InfoItem extends StatelessWidget {
  final IconData icon;
  final String label;
  final String value;

  const _InfoItem({
    required this.icon,
    required this.label,
    required this.value,
  });

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Row(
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
        ),
        const SizedBox(height: 4),
        Text(
          value,
          style: const TextStyle(
            fontSize: 16,
            fontWeight: FontWeight.w600,
            color: AppTheme.textPrimary,
          ),
        ),
      ],
    );
  }
}

/// Start Production Dialog
class StartProductionDialog extends ConsumerStatefulWidget {
  const StartProductionDialog({super.key});

  @override
  ConsumerState<StartProductionDialog> createState() => _StartProductionDialogState();
}

class _StartProductionDialogState extends ConsumerState<StartProductionDialog> {
  Machine? _selectedMachine;
  Mold? _selectedMold;
  final _materialController = TextEditingController();
  bool _isLoading = false;

  @override
  void dispose() {
    _materialController.dispose();
    super.dispose();
  }

  Future<void> _startProduction() async {
    if (_selectedMachine == null) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('الرجاء اختيار آلة')),
      );
      return;
    }

    setState(() => _isLoading = true);

    try {
      final dio = ref.read(dioProvider);
      await dio.post('/production/start', data: {
        'machine_id': _selectedMachine!.id,
        'mold_id': _selectedMold?.id,
        'material_used': _materialController.text,
        'injection_temp': 220,
        'mold_temp': 25,
        'cycle_time': 30,
      });

      if (mounted) {
        Navigator.pop(context);
        ref.invalidate(productionsProvider);
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(content: Text('تم بدء الإنتاج بنجاح')),
        );
      }
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('Error: $e')),
        );
      }
    } finally {
      if (mounted) {
        setState(() => _isLoading = false);
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    final machinesAsync = ref.watch(productionMachinesProvider);
    final moldsAsync = ref.watch(productionMoldsProvider);

    return AlertDialog(
      title: const Text('بدء إنتاج جديد'),
      content: SizedBox(
        width: 400,
        child: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            // Machine Selection
            const Text('اختر الآلة', style: TextStyle(fontWeight: FontWeight.w600)),
            const SizedBox(height: 8),
            machinesAsync.when(
              loading: () => const CircularProgressIndicator(),
              error: (e, s) => Text('Error: $e'),
              data: (machines) => DropdownButtonFormField<Machine>(
                value: _selectedMachine,
                decoration: const InputDecoration(
                  hintText: 'اختر آلة',
                ),
                items: machines.map((m) => DropdownMenuItem(
                  value: m,
                  child: Text('${m.code ?? m.name} (${m.tonnage}T)'),
                )).toList(),
                onChanged: (v) => setState(() => _selectedMachine = v),
              ),
            ),
            const SizedBox(height: 16),

            // Mold Selection
            const Text('اختر القالب (اختياري)', style: TextStyle(fontWeight: FontWeight.w600)),
            const SizedBox(height: 8),
            moldsAsync.when(
              loading: () => const CircularProgressIndicator(),
              error: (e, s) => Text('Error: $e'),
              data: (molds) => DropdownButtonFormField<Mold?>(
                value: _selectedMold,
                decoration: const InputDecoration(
                  hintText: 'اختر قالب',
                ),
                items: [
                  const DropdownMenuItem(value: null, child: Text('بدون قالب')),
                  ...molds.map((m) => DropdownMenuItem(
                    value: m,
                    child: Text('${m.code} - ${m.name}'),
                  )),
                ],
                onChanged: (v) => setState(() => _selectedMold = v),
              ),
            ),
            const SizedBox(height: 16),

            // Material
            const Text('المادة المستخدمة', style: TextStyle(fontWeight: FontWeight.w600)),
            const SizedBox(height: 8),
            TextField(
              controller: _materialController,
              decoration: const InputDecoration(
                hintText: 'PP, ABS, etc.',
              ),
            ),
          ],
        ),
      ),
      actions: [
        TextButton(
          onPressed: () => Navigator.pop(context),
          child: const Text('إلغاء'),
        ),
        ElevatedButton(
          onPressed: _isLoading ? null : _startProduction,
          child: _isLoading
              ? const SizedBox(
                  width: 20,
                  height: 20,
                  child: CircularProgressIndicator(strokeWidth: 2),
                )
              : const Text('بدء'),
        ),
      ],
    );
  }
}