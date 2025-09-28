import 'package:flutter/material.dart';

void main() {
  runApp(MyApp());
}

class MyApp extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'GreenGuardian',
      theme: ThemeData(primarySwatch: Colors.green, scaffoldBackgroundColor: Colors.white),
      home: HomeScreen(),
    );
  }
}

class HomeScreen extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text('GreenGuardian')),
      body: Padding(
        padding: EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Card(
              elevation: 4,
              shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
              child: Padding(
                padding: EdgeInsets.all(16),
                child: Row(
                  mainAxisAlignment: MainAxisAlignment.spaceBetween,
                  children: [
                    Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                      Text('Eco Score', style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold)),
                      SizedBox(height:8),
                      Text('120 pts', style: TextStyle(fontSize: 28, color: Colors.green)),
                    ]),
                    ElevatedButton(
                      onPressed: () {},
                      child: Text('Scan Waste'),
                      style: ElevatedButton.styleFrom(shape: StadiumBorder()),
                    )
                  ],
                ),
              ),
            ),
            SizedBox(height:16),
            Text('Vouchers', style: TextStyle(fontSize:16, fontWeight: FontWeight.bold)),
            SizedBox(height:8),
            Expanded(child: Center(child: Text('Voucher list will appear here.'))),
          ],
        ),
      ),
    );
  }
}
