/// FOMS - API Client Configuration
/// نظام إدارة عمليات المصنع - عميل API
///这小子: Dio HTTP Client with JWT Interceptor

import 'package:dio/dio.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:shared_preferences/shared_preferences.dart';

/// API Configuration
class ApiConfig {
  static const String baseUrl = 'http://localhost:8000/api/v1';
  static const Duration timeout = Duration(seconds: 30);
}

/// Token Storage Keys
class TokenStorage {
  static const String accessToken = 'access_token';
  static const String userId = 'user_id';
  static const String username = 'username';
  static const String role = 'role';
}

/// SharedPreferences Provider
final sharedPreferencesProvider = Provider<SharedPreferences>((ref) {
  throw UnimplementedError('SharedPreferences must be overridden');
});

/// Dio Client Provider
final dioProvider = Provider<Dio>((ref) {
  final prefs = ref.watch(sharedPreferencesProvider);
  final dio = Dio(BaseOptions(
    baseUrl: ApiConfig.baseUrl,
    connectTimeout: ApiConfig.timeout,
    receiveTimeout: ApiConfig.timeout,
    headers: {
      'Content-Type': 'application/json',
      'Accept': 'application/json',
    },
  ));

  /// Token Interceptor
  dio.interceptors.add(InterceptorsWrapper(
    onRequest: (options, handler) async {
      final token = prefs.getString(TokenStorage.accessToken);
      if (token != null && token.isNotEmpty) {
        options.headers['Authorization'] = 'Bearer $token';
      }
      return handler.next(options);
    },
    onError: (error, handler) async {
      if (error.response?.statusCode == 401) {
        await prefs.remove(TokenStorage.accessToken);
      }
      return handler.next(error);
    },
  ));

  return dio;
});

/// API Response Models
class ApiResponse<T> {
  final bool success;
  final T? data;
  final String? message;
  final int? statusCode;

  ApiResponse({
    required this.success,
    this.data,
    this.message,
    this.statusCode,
  });

  factory ApiResponse.fromDioError(DioException e) {
    String message = 'حدث خطأ غير متوقع';
    switch (e.type) {
      case DioExceptionType.connectionTimeout:
        message = 'انتهت مهلة الاتصال';
        break;
      case DioExceptionType.receiveTimeout:
        message = 'انتهت مهلة الاستجابة';
        break;
      case DioExceptionType.badResponse:
        final data = e.response?.data;
        if (data is Map && data.containsKey('detail')) {
          message = data['detail'].toString();
        }
        break;
      default:
        message = 'حدث خطأ في الاتصال';
    }
    return ApiResponse(success: false, message: message);
  }
}