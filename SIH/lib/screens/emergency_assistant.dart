import 'package:flutter/material.dart';
import '../services/api_service.dart';

class EmergencyAssistantApp extends StatelessWidget {
  const EmergencyAssistantApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      debugShowCheckedModeBanner: false,
      home: EmergencyAssistantPage(),
    );
  }
}

class EmergencyAssistantPage extends StatefulWidget {
  const EmergencyAssistantPage({super.key});

  @override
  State<EmergencyAssistantPage> createState() => _EmergencyAssistantPageState();
}

class _EmergencyAssistantPageState extends State<EmergencyAssistantPage> {
  final TextEditingController _controller = TextEditingController();
  final ApiService _apiService = ApiService();

  final List<Map<String, dynamic>> messages = [
    {
      "isUser": false,
      "text":
          "Hi! I'm your Emergency Assistant. Please describe what happened — I’ll give you first aid steps and show nearby hospitals."
    }
  ];

  Future<void> _sendMessage() async {
    String userMessage = _controller.text.trim();
    if (userMessage.isEmpty) return;

    setState(() {
      messages.add({"isUser": true, "text": userMessage});
    });
    _controller.clear();

    final response = await _apiService.sendEmergencyMessage(userMessage);

    setState(() {
      messages.add({
        "isUser": false,
        "text": response["text"],
      });

      // Optionally show hospitals if returned
      if (response["hospitals"].isNotEmpty) {
        messages.add({
          "isUser": false,
          "text": "🏥 Nearby Hospitals:\n" +
              response["hospitals"]
                  .map((h) =>
                      "${h['name']} — ${h['distance']}\nDoctors: ${h['doctors']}\nBeds: ${h['beds']}\nVentilators: ${h['ventilators']}\nBlood: ${h['blood']}\n")
                  .join("\n")
        });
      }
    });
  }

  Widget _buildMessageBubble(Map<String, dynamic> msg) {
    bool isUser = msg["isUser"];
    return Align(
      alignment: isUser ? Alignment.centerRight : Alignment.centerLeft,
      child: Container(
        constraints: const BoxConstraints(maxWidth: 320),
        margin: const EdgeInsets.symmetric(vertical: 6, horizontal: 12),
        padding: const EdgeInsets.all(12),
        decoration: BoxDecoration(
          color: isUser ? Colors.teal.shade100 : Colors.blue.shade50,
          borderRadius: BorderRadius.circular(16),
        ),
        child: Text(msg["text"]),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text("Emergency Assistant"),
        backgroundColor: Colors.teal,
        centerTitle: true,
      ),
      body: Column(
        children: [
          Expanded(
            child: ListView.builder(
              itemCount: messages.length,
              itemBuilder: (context, index) =>
                  _buildMessageBubble(messages[index]),
            ),
          ),
          Padding(
            padding: const EdgeInsets.all(10),
            child: Row(
              children: [
                Expanded(
                  child: TextField(
                    controller: _controller,
                    decoration: InputDecoration(
                      hintText: "Describe your emergency...",
                      border: OutlineInputBorder(
                        borderRadius: BorderRadius.circular(25),
                      ),
                      filled: true,
                      fillColor: Colors.grey.shade100,
                    ),
                  ),
                ),
                const SizedBox(width: 8),
                CircleAvatar(
                  backgroundColor: Colors.teal,
                  child: IconButton(
                    icon: const Icon(Icons.send, color: Colors.white),
                    onPressed: _sendMessage,
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
