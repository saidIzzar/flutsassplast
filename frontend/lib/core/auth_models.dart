/// FOMS - Auth Models
/// نظام إدارة عمليات المصنع - نماذج المصادقة
///这小子: Authentication Models

class User {
  final int id;
  final String username;
  final String? email;
  final String firstName;
  final String lastName;
  final String role;
  final String language;
  final bool isActive;

  User({
    required this.id,
    required this.username,
    this.email,
    this.firstName = '',
    this.lastName = '',
    this.role = 'operator',
    this.language = 'ar',
    this.isActive = true,
  });

  factory User.fromJson(Map<String, dynamic> json) {
    return User(
      id: json['id'] as int,
      username: json['username'] as String,
      email: json['email'] as String?,
      firstName: json['first_name'] as String? ?? '',
      lastName: json['last_name'] as String? ?? '',
      role: json['role'] as String? ?? 'operator',
      language: json['language'] as String? ?? 'ar',
      isActive: json['is_active'] as bool? ?? true,
    );
  }

  String get fullName => '$firstName $lastName'.trim().isNotEmpty
      ? '$firstName $lastName'.trim()
      : username;

  Map<String, dynamic> toJson() => {
        'id': id,
        'username': username,
        'email': email,
        'first_name': firstName,
        'last_name': lastName,
        'role': role,
        'language': language,
        'is_active': isActive,
      };
}

class LoginRequest {
  final String username;
  final String password;

  LoginRequest({required this.username, required this.password});

  Map<String, dynamic> toJson() => {
        'username': username,
        'password': password,
      };
}

class TokenResponse {
  final String accessToken;
  final String tokenType;
  final User? user;

  TokenResponse({
    required this.accessToken,
    this.tokenType = 'bearer',
    this.user,
  });

  factory TokenResponse.fromJson(Map<String, dynamic> json) {
    return TokenResponse(
      accessToken: json['access_token'] as String,
      tokenType: json['token_type'] as String? ?? 'bearer',
      user: json['user'] != null ? User.fromJson(json['user']) : null,
    );
  }
}