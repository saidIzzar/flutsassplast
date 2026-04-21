/// FOMS - App Entry Point
/// نظام إدارة عمليات المصنع - نقطة الدخول
///小子: Main Application Entry

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'core/api_client.dart';
import 'core/auth_provider.dart';
import 'features/auth/login_screen.dart';
import 'shared/theme/app_theme.dart';
import 'features/dashboard/dashboard_screen.dart';

void main() async {
  WidgetsFlutterBinding.ensureInitialized();

  // Initialize SharedPreferences
  final prefs = await SharedPreferences.getInstance();

  runApp(
    ProviderScope(
      overrides: [
        sharedPreferencesProvider.overrideWithValue(prefs),
      ],
      child: const FOMSApp(),
    ),
  );
}

class FOMSApp extends ConsumerWidget {
  const FOMSApp({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    return MaterialApp(
      title: 'FOMS - نظام إدارة عمليات المصنع',
      debugShowCheckedModeBanner: false,
      theme: AppTheme.darkTheme,
      home: const AuthWrapper(),
    );
  }
}

/// Auth Wrapper - Redirects based on auth state
class AuthWrapper extends ConsumerWidget {
  const AuthWrapper({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final authState = ref.watch(authProvider);

    return Directionality(
      textDirection: TextDirection.rtl,
      child: Scaffold(
        body: _buildBody(authState),
      ),
    );
  }

  Widget _buildBody(AuthState authState) {
    // Show loading while checking auth
    if (authState.status == AuthStatus.initial || authState.status == AuthStatus.loading) {
      return const SplashScreen();
    }

    // Show dashboard if authenticated
    if (authState.status == AuthStatus.authenticated) {
      return const DashboardScreen();
    }

    // Show login for unauthenticated or error states
    return const LoginScreen();
  }
}

/// Splash Screen
class SplashScreen extends StatelessWidget {
  const SplashScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Center(
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          const Icon(
            Icons.factory,
            size: 80,
            color: AppTheme.primaryColor,
          ),
          const SizedBox(height: 24),
          const Text(
            'FOMS',
            style: TextStyle(
              fontSize: 32,
              fontWeight: FontWeight.bold,
              color: AppTheme.textPrimary,
            ),
          ),
          const SizedBox(height: 8),
          const Text(
            'نظام إدارة عمليات المصنع',
            style: TextStyle(
              fontSize: 16,
              color: AppTheme.textSecondary,
            ),
          ),
          const SizedBox(height: 32),
          const CircularProgressIndicator(),
        ],
      ),
    );
  }
}