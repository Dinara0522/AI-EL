import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:ai_el/main.dart' as app;

Future<void> unlock(WidgetTester tester) async {
  for (final key in ['2','5','8','0','=']) {
    await tester.tap(find.text(key));
    await tester.pumpAndSettle();
  }
}
void main() {
  testWidgets('Calculator starts locked and calculates', (tester) async {
    app.main(); await tester.pumpAndSettle();
    expect(find.byType(NavigationBar), findsNothing);
    for (final key in ['2','+','3','=']) { await tester.tap(find.text(key)); await tester.pumpAndSettle(); }
    expect(find.text('5'), findsNWidgets(2));
  });
  testWidgets('AI-EL starts and displays navigation', (tester) async {
    app.main();
    await tester.pumpAndSettle();

    await unlock(tester);
    expect(find.text('AI-EL'), findsWidgets);
    expect(find.byType(NavigationBar), findsOneWidget);
    expect(tester.takeException(), isNull);
  });

  testWidgets('SOS opens confirmation dialog', (tester) async {
    app.main();
    await tester.pumpAndSettle();

    await unlock(tester);
    await tester.tap(find.text('SOS'));
    await tester.pumpAndSettle();

    expect(find.text('112'), findsOneWidget);
    expect(find.text('102'), findsOneWidget);

    await tester.tap(find.text('112'));
    await tester.pumpAndSettle();

    expect(find.byType(AlertDialog), findsOneWidget);
    expect(tester.takeException(), isNull);
  });
}

