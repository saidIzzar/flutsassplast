/// FOMS - Auth State Management
/// نظام إدارة عمليات المصنع - إدارة حالة المصادقة
///这小子: Authentication State with Riverpod

import 'package:dio/dio.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'api_client.dart';
import 'auth_models.dart';

/// Auth State
enum AuthStatus { initial, loading, authenticated, unauthenticated, error }

class AuthState {
  final AuthStatus status;
  final User? user;
  final String? error;

  AuthState({
    this.status = AuthStatus.initial,
    this.user,
    this.error,
  });

  bool get isAuthenticated => status == AuthStatus.authenticated;
  bool get isLoading => status == AuthStatus.loading;
  bool get showLogin => status == AuthStatus.unauthenticated || status == AuthStatus.error || status == AuthStatus.initial;

  AuthState copyWith({
    AuthStatus? status,
    User? user,
    String? error,
  }) {
    return AuthState(
      status: status ?? this.status,
      user: user ?? this.user,
      error: error,
    );
  }
}

/// Auth Notifier
class AuthNotifier extends StateNotifier<AuthState> {
  final Dio _dio;
  final SharedPreferences _prefs;

  AuthNotifier(this._dio, this._prefs) : super(AuthState()) {
    // Start with unauthenticated, don't auto-check
    state = AuthState(status: AuthStatus.unauthenticated);
  }

  Future<bool> login(LoginRequest request) async {
    state = state.copyWith(status: AuthStatus.loading, error: null);
    
    print("Login attempt: ${request.username}");
    
    try {
      final response = await _dio.post('/auth/login', data: request.toJson());
      print("Login response: ${response.data}");
      
      final tokenData = TokenResponse.fromJson(response.data);

      await _prefs.setString(TokenStorage.accessToken, tokenData.accessToken);
      await _prefs.setString(TokenStorage.userId, tokenData.user!.id.toString());
      await _prefs.setString(TokenStorage.username, tokenData.user!.username);

      state = AuthState(
        status: AuthStatus.authenticated,
        user: tokenData.user,
      );
      return true;
    } on DioException catch (e) {
      print("Login error: ${e.response?.data}");
      String errorMsg = 'فشل تسجيل الدخول';
      if (e.response?.data is Map) {
        errorMsg = e.response?.data['detail'] ?? errorMsg;
      }
      state = AuthState(
        status: AuthStatus.error,
        error: errorMsg,
      );
      return false;
    } catch (e) {
      print("Login error: $e");
      state = AuthState(
        status: AuthStatus.error,
        error: 'حدث خطأ غير متوقع',
      );
      return false;
    }
  }

  Future<void> logout() async {
    await _prefs.remove(TokenStorage.accessToken);
    state = AuthState(status: AuthStatus.unauthenticated);
  }
}

/// Auth Provider
final authProvider = StateNotifierProvider<AuthNotifier, AuthState>((ref) {
  final dio = ref.watch(dioProvider);
  final prefs = ref.watch(sharedPreferencesProvider);
  return AuthNotifier(dio, prefs);
});

/// Current User Provider
final currentUserProvider = Provider<User?>((ref) {
  return ref.watch(authProvider).user;
});