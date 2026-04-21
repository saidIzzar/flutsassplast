/// FOMS - Dashboard Screen
/// نظام إدارة عمليات المصنع - شاشة لوحة التحكم
/// 小子: Main Dashboard with Statistics and Charts

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:fl_chart/fl_chart.dart';
import '../../core/api_client.dart';
import '../../shared/theme/app_theme.dart';
import '../machines/machines_screen.dart';
import '../molds/molds_screen.dart';
import '../production/production_screen.dart';
import '../storage/storage_screen.dart';

/// Dashboard Data Provider
final dashboardDataProvider = FutureProvider<Map<String, dynamic>>((ref) async {
  final dio = ref.watch(dioProvider);
  final response = await dio.get('/dashboard/stats');
  print("Dashboard API Response: ${response.data}");
  return response.data as Map<String, dynamic>;
});

class DashboardScreen extends ConsumerWidget {
  const DashboardScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    return Scaffold(
      body: Directionality(
        textDirection: TextDirection.rtl,
        child: Row(
          children: [
            // Sidebar
            const Sidebar(),
            // Main Content
            Expanded(
              child: Column(
                children: [
                  // Top Bar
                  const TopBar(),
                  // Dashboard Content
                  Expanded(
                    child: DashboardContent(),
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}

/// Sidebar Widget
class Sidebar extends StatelessWidget {
  const Sidebar({super.key});

  @override
  Widget build(BuildContext context) {
    return Container(
      width: 250,
      color: AppTheme.surfaceColor,
      child: Column(
        children: [
          // Logo
          Container(
            padding: const EdgeInsets.all(24),
            child: const Row(
              children: [
                Icon(
                  Icons.factory,
                  color: AppTheme.primaryColor,
                  size: 32,
                ),
                SizedBox(width: 12),
                Text(
                  'FOMS',
                  style: TextStyle(
                    fontSize: 24,
                    fontWeight: FontWeight.bold,
                    color: AppTheme.textPrimary,
                  ),
                ),
              ],
            ),
          ),
          const Divider(),
          // Menu Items
          Expanded(
            child: ListView(
              padding: const EdgeInsets.all(12),
              children: [
                _SidebarItem(
                  icon: Icons.dashboard,
                  title: 'لوحة التحكم',
                  isSelected: true,
                  onTap: () {},
                ),
                _SidebarItem(
                  icon: Icons.precision_manufacturing,
                  title: 'الآلات',
                  onTap: () => Navigator.push(
                    context,
                    MaterialPageRoute(
                      builder: (_) => const MachinesScreen(),
                    ),
                  ),
                ),
                _SidebarItem(
                  icon: Icons.view_comfy,
                  title: 'القوالب',
                  onTap: () => Navigator.push(
                    context,
                    MaterialPageRoute(
                      builder: (_) => const MoldsScreen(),
                    ),
                  ),
                ),
                _SidebarItem(
                  icon: Icons.play_arrow,
                  title: 'الإنتاج',
                  onTap: () => Navigator.push(
                    context,
                    MaterialPageRoute(
                      builder: (_) => const ProductionScreen(),
                    ),
                  ),
                ),
                _SidebarItem(
                  icon: Icons.warehouse,
                  title: 'التخزين',
                  onTap: () => Navigator.push(
                    context,
                    MaterialPageRoute(
                      builder: (_) => const StorageScreen(),
                    ),
                  ),
                ),
              ],
            ),
          ),
          // Version
          const Padding(
            padding: EdgeInsets.all(16),
            child: Text(
              'الإصدار 1.0.0',
              style: TextStyle(
                fontSize: 12,
                color: AppTheme.textSecondary,
              ),
            ),
          ),
        ],
      ),
    );
  }
}

class _SidebarItem extends StatelessWidget {
  final IconData icon;
  final String title;
  final bool isSelected;
  final VoidCallback onTap;

  const _SidebarItem({
    required this.icon,
    required this.title,
    this.isSelected = false,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    return Container(
      margin: const EdgeInsets.only(bottom: 8),
      child: Material(
        color: isSelected ? AppTheme.primaryColor.withOpacity(0.2) : Colors.transparent,
        borderRadius: BorderRadius.circular(8),
        child: InkWell(
          onTap: onTap,
          borderRadius: BorderRadius.circular(8),
          child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
            child: Row(
              children: [
                Icon(
                  icon,
                  color: isSelected ? AppTheme.primaryColor : AppTheme.textSecondary,
                  size: 20,
                ),
                const SizedBox(width: 12),
                Text(
                  title,
                  style: TextStyle(
                    color: isSelected ? AppTheme.primaryColor : AppTheme.textPrimary,
                    fontWeight: isSelected ? FontWeight.w600 : FontWeight.normal,
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

/// Top Bar Widget
class TopBar extends ConsumerWidget {
  const TopBar({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    return Container(
      height: 60,
      padding: const EdgeInsets.symmetric(horizontal: 24),
      decoration: const BoxDecoration(
        color: AppTheme.surfaceColor,
        border: Border(
          bottom: BorderSide(color: AppTheme.cardColor),
        ),
      ),
      child: Row(
        children: [
          const Text(
            'لوحة التحكم',
            style: TextStyle(
              fontSize: 20,
              fontWeight: FontWeight.w600,
              color: AppTheme.textPrimary,
            ),
          ),
          const Spacer(),
          IconButton(
            icon: const Icon(Icons.notifications),
            color: AppTheme.textSecondary,
            onPressed: () {},
          ),
          const SizedBox(width: 8),
          CircleAvatar(
            radius: 16,
            backgroundColor: AppTheme.primaryColor,
            child: const Icon(
              Icons.person,
              size: 18,
              color: Colors.white,
            ),
          ),
        ],
      ),
    );
  }
}

/// Dashboard Content
class DashboardContent extends ConsumerWidget {
  const DashboardContent({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final dataAsync = ref.watch(dashboardDataProvider);

    return dataAsync.when(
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
      data: (data) => SingleChildScrollView(
        padding: const EdgeInsets.all(24),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            // Stats Cards
            _buildStatsRow(data),
            const SizedBox(height: 24),
            // Charts Row
            Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                // Machine Status Chart
                Expanded(
                  child: _MachineStatusChart(
                    machines: data['machines'] ?? {},
                  ),
                ),
                const SizedBox(width: 24),
                // Production Chart
                Expanded(
                  child: _ProductionChart(
                    production: data['production'] ?? {},
                  ),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildStatsRow(Map<String, dynamic> data) {
    final machines = data['machines'] ?? {};
    final molds = data['molds'] ?? {};
    final production = data['production'] ?? {};

    return Row(
      children: [
        Expanded(
          child: _StatCard(
            title: 'الآلات',
            value: machines['total']?.toString() ?? '0',
            subtitle: '${machines['running'] ?? 0} تعمل',
            icon: Icons.precision_manufacturing,
            color: AppTheme.primaryColor,
          ),
        ),
        const SizedBox(width: 16),
        Expanded(
          child: _StatCard(
            title: 'القوالب',
            value: molds['total']?.toString() ?? '0',
            subtitle: '${molds['active'] ?? 0} نشط',
            icon: Icons.view_comfy,
            color: AppTheme.secondaryColor,
          ),
        ),
        const SizedBox(width: 16),
        Expanded(
          child: _StatCard(
            title: 'الإنتاج',
            value: production['total']?.toString() ?? '0',
            subtitle: '${production['running'] ?? 0} نشط',
            icon: Icons.play_arrow,
            color: AppTheme.warningColor,
          ),
        ),
        const SizedBox(width: 16),
        Expanded(
          child: _StatCard(
            title: 'المُنتَج',
            value: production['total_produced']?.toString() ?? '0',
            subtitle: 'قطعة',
            icon: Icons.inventory,
            color: AppTheme.successColor,
          ),
        ),
      ],
    );
  }
}

class _StatCard extends StatelessWidget {
  final String title;
  final String value;
  final String subtitle;
  final IconData icon;
  final Color color;

  const _StatCard({
    required this.title,
    required this.value,
    required this.subtitle,
    required this.icon,
    required this.color,
  });

  @override
  Widget build(BuildContext context) {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(20),
        child: Row(
          children: [
            Container(
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: color.withOpacity(0.2),
                borderRadius: BorderRadius.circular(12),
              ),
              child: Icon(icon, color: color, size: 24),
            ),
            const SizedBox(width: 16),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    title,
                    style: const TextStyle(
                      fontSize: 12,
                      color: AppTheme.textSecondary,
                    ),
                  ),
                  const SizedBox(height: 4),
                  Text(
                    value,
                    style: const TextStyle(
                      fontSize: 24,
                      fontWeight: FontWeight.bold,
                      color: AppTheme.textPrimary,
                    ),
                  ),
                  Text(
                    subtitle,
                    style: const TextStyle(
                      fontSize: 12,
                      color: AppTheme.textSecondary,
                    ),
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class _MachineStatusChart extends StatelessWidget {
  final Map<String, dynamic> machines;

  const _MachineStatusChart({required this.machines});

  @override
  Widget build(BuildContext context) {
    final running = (machines['running'] ?? 0) as int;
    final idle = (machines['idle'] ?? 0) as int;
    final maintenance = (machines['maintenance'] ?? 0) as int;
    final total = (machines['total'] ?? 1) as int;

    return Card(
      child: Padding(
        padding: const EdgeInsets.all(20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Text(
              'حالة الآلات',
              style: TextStyle(
                fontSize: 16,
                fontWeight: FontWeight.w600,
                color: AppTheme.textPrimary,
              ),
            ),
            const SizedBox(height: 24),
            SizedBox(
              height: 200,
              child: PieChart(
                PieChartData(
                  sectionsSpace: 2,
                  centerSpaceRadius: 40,
                  sections: [
                    if (running > 0)
                      PieChartSectionData(
                        value: running.toDouble(),
                        title: '$running',
                        color: AppTheme.runningColor,
                        radius: 50,
                        titleStyle: const TextStyle(
                          fontSize: 14,
                          fontWeight: FontWeight.bold,
                          color: Colors.white,
                        ),
                      ),
                    if (idle > 0)
                      PieChartSectionData(
                        value: idle.toDouble(),
                        title: '$idle',
                        color: AppTheme.idleColor,
                        radius: 50,
                        titleStyle: const TextStyle(
                          fontSize: 14,
                          fontWeight: FontWeight.bold,
                          color: Colors.white,
                        ),
                      ),
                    if (maintenance > 0)
                      PieChartSectionData(
                        value: maintenance.toDouble(),
                        title: '$maintenance',
                        color: AppTheme.maintenanceColor,
                        radius: 50,
                        titleStyle: const TextStyle(
                          fontSize: 14,
                          fontWeight: FontWeight.bold,
                          color: Colors.white,
                        ),
                      ),
                  ],
                ),
              ),
            ),
            const SizedBox(height: 16),
            Row(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                _LegendItem(color: AppTheme.runningColor, label: 'تعمل'),
                const SizedBox(width: 24),
                _LegendItem(color: AppTheme.idleColor, label: 'خمول'),
                const SizedBox(width: 24),
                _LegendItem(color: AppTheme.maintenanceColor, label: 'صيانة'),
              ],
            ),
          ],
        ),
      ),
    );
  }
}

class _ProductionChart extends StatelessWidget {
  final Map<String, dynamic> production;

  const _ProductionChart({required this.production});

  @override
  Widget build(BuildContext context) {
    final total = (production['total'] ?? 10) as int;

    return Card(
      child: Padding(
        padding: const EdgeInsets.all(20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Text(
              'الإنتاج',
              style: TextStyle(
                fontSize: 16,
                fontWeight: FontWeight.w600,
                color: AppTheme.textPrimary,
              ),
            ),
            const SizedBox(height: 24),
            SizedBox(
              height: 200,
              child: BarChart(
                BarChartData(
                  alignment: BarChartAlignment.spaceAround,
                  maxY: (total * 1.2).toDouble(),
                  barGroups: [
                    _makeBarGroup(0, (production['running'] ?? 1).toDouble(), AppTheme.primaryColor),
                    _makeBarGroup(1, (production['completed'] ?? 5).toDouble(), AppTheme.secondaryColor),
                    _makeBarGroup(2, (production['stopped'] ?? 3).toDouble(), AppTheme.warningColor),
                  ],
                  titlesData: FlTitlesData(
                    show: true,
                    bottomTitles: AxisTitles(
                      sideTitles: SideTitles(
                        showTitles: true,
                        getTitlesWidget: (value, meta) {
                          final titles = ['نشط', 'مكتمل', 'متوقف'];
                          return Padding(
                            padding: const EdgeInsets.only(top: 8),
                            child: Text(
                              titles[value.toInt()],
                              style: const TextStyle(
                                color: AppTheme.textSecondary,
                                fontSize: 12,
                              ),
                            ),
                          );
                        },
                      ),
                    ),
                    leftTitles: const AxisTitles(
                      sideTitles: SideTitles(showTitles: false),
                    ),
                    topTitles: const AxisTitles(
                      sideTitles: SideTitles(showTitles: false),
                    ),
                    rightTitles: const AxisTitles(
                      sideTitles: SideTitles(showTitles: false),
                    ),
                  ),
                  gridData: const FlGridData(show: false),
                  borderData: FlBorderData(show: false),
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }

  BarChartGroupData _makeBarGroup(int x, double y, Color color) {
    return BarChartGroupData(
      x: x,
      barRods: [
        BarChartRodData(
          toY: y,
          color: color,
          width: 40,
          borderRadius: const BorderRadius.vertical(top: Radius.circular(6)),
        ),
      ],
    );
  }
}

class _LegendItem extends StatelessWidget {
  final Color color;
  final String label;

  const _LegendItem({required this.color, required this.label});

  @override
  Widget build(BuildContext context) {
    return Row(
      children: [
        Container(
          width: 12,
          height: 12,
          decoration: BoxDecoration(
            color: color,
            borderRadius: BorderRadius.circular(3),
          ),
        ),
        const SizedBox(width: 6),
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