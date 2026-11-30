import '../core/api_client.dart';
import '../core/token_storage.dart';

class AuthService {
  Future<void> register({
    required String fullName,
    required String email,
    String? mobileNumber,
    required String password,
  }) async {
    await ApiClient.post('/api/auth/register', {
      'full_name': fullName.trim(),
      'email': email.trim().toLowerCase(),
      'mobile_number': mobileNumber?.trim(),
      'password': password,
    });
  }

  Future<void> login({required String email, required String password}) async {
    final response = await ApiClient.post('/api/auth/login', {
      'email': email.trim().toLowerCase(),
      'password': password,
    });
    final token = response['data']?['token'];
    if (token is! String || token.isEmpty) {
      throw ApiException('The server returned an invalid sign-in response.');
    }
    await TokenStorage.write(token);
  }

  Future<Map<String, dynamic>?> getCurrentUser() async {
    final token = await TokenStorage.read();
    if (token == null || token.isEmpty) return null;
    try {
      final response = await ApiClient.get('/api/auth/me');
      final user = response['data']?['user'];
      return user is Map<String, dynamic> ? user : null;
    } on ApiException catch (error) {
      if (error.statusCode == 401) await TokenStorage.clear();
      return null;
    }
  }

  Future<void> logout() => TokenStorage.clear();
}
