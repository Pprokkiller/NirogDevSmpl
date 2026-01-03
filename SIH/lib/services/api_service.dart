import 'dart:convert';
import 'package:http/http.dart' as http;

class ApiService {
  // ⚠️ 10.0.2.2 = localhost for Android emulator
  // Replace with your PC's IP (e.g., 192.168.x.x) if testing on a physical phone
  final String baseUrl = "http://10.0.2.2:5000/api";

  Future<Map<String, dynamic>> sendEmergencyMessage(String message) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/chat'),
        headers: {"Content-Type": "application/json"},
        body: jsonEncode({"message": message}),
      );

      if (response.statusCode == 200) {
        final data = jsonDecode(response.body);
        return {
          "text": data["text"] ?? "No response from AI.",
          "hospitals": data["hospitals"] ?? []
        };
      } else {
        return {
          "text": "Server error: ${response.statusCode}",
          "hospitals": []
        };
      }
    } catch (e) {
      return {
        "text": "Connection error: $e",
        "hospitals": []
      };
    }
  }
}
