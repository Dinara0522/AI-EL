import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'package:url_launcher/url_launcher.dart';

void main() => runApp(const AiEl());

class AiEl extends StatefulWidget {
  const AiEl({super.key});

  @override
  State<AiEl> createState() => _AiElState();
}

class _AiElState extends State<AiEl> {
  bool kk = false;
  bool busy = false;
  int page = 0;
  final input = TextEditingController();
  final contact = TextEditingController();
  final messages = <Map<String, dynamic>>[];

  String tr(String ru, String kz) => kk ? kz : ru;

  Future<void> send() async {
    final question = input.text.trim();
    if (question.isEmpty || busy) return;
    final language = kk ? 'kk' : 'ru';
    setState(() {
      messages.add({'user': true, 'text': question});
      input.clear();
      busy = true;
    });

    try {
      final response = await http.post(
        Uri.parse(
          'http://10.0.2.2:8001/api/v1/agent/chat',
        ),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({
          'question': question,
          'language': language,
          'retrieval': 'semantic',
          'top_k': 4,
        }),
      ).timeout(const Duration(seconds: 120));

      if (response.statusCode != 200) {
        throw Exception('HTTP ${response.statusCode}');
      }

      final data = jsonDecode(utf8.decode(response.bodyBytes));
      if (!mounted) return;
      setState(() {
        messages.add({
          'user': false,
          'text': data['answer'] ?? '',
          'citations': data['citations'] ?? [],
        });
      });
    } catch (_) {
      if (!mounted) return;
      setState(() {
        messages.add({
          'user': false,
          'text': tr(
            'Не удалось получить ответ. Проверьте подключение к серверу.',
            'Жауап алу мүмкін болмады. Сервер байланысын тексеріңіз.',
          ),
        });
      });
    } finally {
      if (mounted) setState(() => busy = false);
    }
  }

  Future<void> call(String number) async {
    final confirmed = await showDialog<bool>(
      context: pageContext,
      builder: (ctx) => AlertDialog(
        title: Text(tr('Подтвердите звонок', 'Қоңырауды растаңыз')),
        content: Text(number),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(ctx, false),
            child: Text(tr('Отмена', 'Бас тарту')),
          ),
          FilledButton(
            onPressed: () => Navigator.pop(ctx, true),
            child: Text(tr('Позвонить', 'Қоңырау шалу')),
          ),
        ],
      ),
    );
    if (confirmed != true) return;
    bool opened = false;
    try {
      opened = await launchUrl(Uri(scheme: 'tel', path: number));
    } catch (_) {}
    if (!opened && mounted) {
      ScaffoldMessenger.of(pageContext).showSnackBar(
        SnackBar(content: Text(tr(
          'Наберите номер вручную: $number',
          'Нөмірді қолмен теріңіз: $number',
        ))),
      );
    }
  }

  late BuildContext pageContext;

  Widget tile(IconData icon, String title, String subtitle,
      VoidCallback action) {
    return Card(
      child: ListTile(
        contentPadding: const EdgeInsets.all(16),
        leading: Icon(icon, color: const Color(0xFF147D82)),
        title: Text(title, style: const TextStyle(
          fontWeight: FontWeight.bold,
        )),
        subtitle: Text(subtitle),
        trailing: const Icon(Icons.chevron_right),
        onTap: action,
      ),
    );
  }

  Widget home() {
    return ListView(
      padding: const EdgeInsets.all(20),
      children: [
        Container(
          padding: const EdgeInsets.all(24),
          decoration: BoxDecoration(
            color: const Color(0xFF173451),
            borderRadius: BorderRadius.circular(24),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              const Icon(Icons.shield_outlined,
                color: Colors.white, size: 44),
              const SizedBox(height: 16),
              Text(
                tr('Поддержка рядом', 'Қолдау әрқашан жаныңда'),
                style: const TextStyle(
                  color: Colors.white,
                  fontSize: 28,
                  fontWeight: FontWeight.bold,
                ),
              ),
              const SizedBox(height: 12),
              Text(
                tr(
                  'Информация, безопасность и помощь на основе официальных источников.',
                  'Ресми дереккөздерге негізделген ақпарат, қауіпсіздік және көмек.',
                ),
                style: const TextStyle(
                  color: Colors.white70, fontSize: 16),
              ),
            ],
          ),
        ),
        const SizedBox(height: 20),
        tile(Icons.auto_awesome,
          tr('AI-помощник', 'AI көмекші'),
          tr('Задайте вопрос', 'Сұрақ қойыңыз'),
          () => setState(() => page = 1)),
        tile(Icons.emergency_outlined,
          tr('Экстренная помощь', 'Шұғыл көмек'),
          tr('Важные номера', 'Маңызды нөмірлер'),
          () => setState(() => page = 2)),
        tile(Icons.people_outline,
          tr('Доверенный контакт', 'Сенімді байланыс'),
          tr('Связаться с близким', 'Жақын адаммен байланысу'),
          () => setState(() => page = 3)),
        const SizedBox(height: 16),
        Text(tr(
          'AI-EL — информационный прототип. Не заменяет экстренные службы.',
          'AI-EL — ақпараттық прототип. Шұғыл қызметтерді алмастырмайды.',
        )),
      ],
    );
  }

  Widget chat() {
    return Column(
      children: [
        Expanded(
          child: messages.isEmpty
              ? Center(
                  child: Padding(
                    padding: const EdgeInsets.all(24),
                    child: Text(
                      tr('Как я могу вам помочь?',
                         'Сізге қалай көмектесе аламын?'),
                      style: const TextStyle(fontSize: 22),
                      textAlign: TextAlign.center,
                    ),
                  ),
                )
              : ListView.builder(
                  padding: const EdgeInsets.all(16),
                  itemCount: messages.length,
                  itemBuilder: (context, index) {
                    final m = messages[index];
                    final user = m['user'] == true;
                    return Align(
                      alignment: user
                          ? Alignment.centerRight
                          : Alignment.centerLeft,
                      child: Card(
                        color: user
                            ? const Color(0xFFD7EEEC)
                            : Colors.white,
                        child: Padding(
                          padding: const EdgeInsets.all(16),
                          child: Column(
                            crossAxisAlignment:
                                CrossAxisAlignment.start,
                            children: [
                              Text(user ? tr('Вы', 'Сіз') : 'AI-EL',
                                style: const TextStyle(
                                  fontWeight: FontWeight.bold)),
                              const SizedBox(height: 8),
                              SelectableText(m['text'].toString()),
                              for (final c in
                                  (m['citations'] ?? []))
                                TextButton(
                                  onPressed: () async {
                                    final uri = Uri.tryParse(
                                      c['url'].toString());
                                    if (uri != null &&
                                        uri.scheme == 'https') {
                                      await launchUrl(uri,
                                        mode: LaunchMode.externalApplication);
                                    }
                                  },
                                  child: Text(
                                    c['title']?.toString() ??
                                    tr('Источник', 'Дереккөз'),
                                  ),
                                ),
                            ],
                          ),
                        ),
                      ),
                    );
                  },
                ),
        ),
        if (busy) const LinearProgressIndicator(),
        Padding(
          padding: const EdgeInsets.all(12),
          child: Row(
            children: [
              Expanded(
                child: TextField(
                  controller: input,
                  decoration: InputDecoration(
                    hintText: tr('Ваш вопрос...', 'Сұрағыңыз...'),
                    border: const OutlineInputBorder(),
                  ),
                  onSubmitted: (_) => send(),
                ),
              ),
              IconButton(
                onPressed: busy ? null : send,
                icon: const Icon(Icons.send),
              ),
            ],
          ),
        ),
      ],
    );
  }

  Widget emergency() {
    return ListView(
      padding: const EdgeInsets.all(20),
      children: [
        Text(tr('Экстренная помощь', 'Шұғыл көмек'),
          style: const TextStyle(
            fontSize: 26, fontWeight: FontWeight.bold)),
        const SizedBox(height: 16),
        tile(Icons.emergency, '112',
          tr('Единая экстренная служба', 'Бірыңғай шұғыл қызмет'),
          () => call('112')),
        tile(Icons.local_police, '102',
          tr('Полиция', 'Полиция'),
          () => call('102')),
        tile(Icons.medical_services, '103',
          tr('Скорая помощь', 'Жедел жәрдем'),
          () => call('103')),
        tile(Icons.support_agent, '111',
          tr('Контакт-центр помощи семье', 'Отбасына көмек орталығы'),
          () => call('111')),
      ],
    );
  }

  Widget contacts() {
    return ListView(
      padding: const EdgeInsets.all(20),
      children: [
        Text(tr('Доверенный контакт', 'Сенімді байланыс'),
          style: const TextStyle(
            fontSize: 24, fontWeight: FontWeight.bold)),
        const SizedBox(height: 20),
        TextField(
          controller: contact,
          keyboardType: TextInputType.phone,
          decoration: InputDecoration(
            labelText: tr('Номер телефона', 'Телефон нөмірі'),
            border: const OutlineInputBorder(),
          ),
        ),
        const SizedBox(height: 16),
        FilledButton.icon(
          onPressed: () {
            final number = contact.text.trim();
            if (RegExp(r'^\+?[0-9]{7,15}$').hasMatch(number)) {
              call(number);
            } else {
              ScaffoldMessenger.of(pageContext).showSnackBar(
                SnackBar(content: Text(tr(
                  'Введите корректный номер',
                  'Дұрыс нөмір енгізіңіз',
                ))),
              );
            }
          },
          icon: const Icon(Icons.phone),
          label: Text(tr('Позвонить', 'Қоңырау шалу')),
        ),
        Text(tr(
          'Номер и история чата не сохраняются приложением после закрытия.',
          'Нөмір мен чат тарихы қолданба жабылғаннан кейін сақталмайды.',
        )),
        const SizedBox(height: 24),
        OutlinedButton(
          onPressed: busy ? null : () {
            setState(() {
              messages.clear();
              contact.clear();
              input.clear();
            });
          },
          child: Text(tr('Очистить данные', 'Деректерді тазалау')),
        ),
      ],
    );
  }

  @override
  void dispose() {
    input.dispose();
    contact.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'AI-EL',
      theme: ThemeData(
        useMaterial3: true,
        colorScheme: ColorScheme.fromSeed(
          seedColor: const Color(0xFF147D82),
        ),
        scaffoldBackgroundColor: const Color(0xFFF2F6F8),
      ),
      home: Scaffold(
        appBar: AppBar(
          title: const Text('AI-EL',
            style: TextStyle(fontWeight: FontWeight.bold)),
          actions: [
            TextButton(
              onPressed: () => setState(() => kk = !kk),
              child: Text(kk ? 'KZ | RU' : 'RU | KZ'),
            ),
          ],
        ),
        body: Builder(
          builder: (ctx) {
            pageContext = ctx;
            return _PageContent(
              child: [home(), chat(), emergency(), contacts()][page],
            );
          },
        ),
        bottomNavigationBar: NavigationBar(
          selectedIndex: page,
          onDestinationSelected: (i) => setState(() => page = i),
          destinations: [
            NavigationDestination(
              icon: const Icon(Icons.home_outlined),
              label: tr('Главная', 'Басты бет')),
            NavigationDestination(
              icon: const Icon(Icons.chat_outlined),
              label: tr('AI-чат', 'AI чат')),
            NavigationDestination(
              icon: const Icon(Icons.shield_outlined),
              label: 'SOS'),
            NavigationDestination(
              icon: const Icon(Icons.people_outline),
              label: tr('Контакты', 'Байланыс')),
          ],
        ),
      ),
    );
  }
}

class _PageContent extends StatelessWidget {
  final Widget child;
  const _PageContent({required this.child});

  @override
  Widget build(BuildContext context) => child;
}

