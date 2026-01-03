import 'package:flutter/material.dart';
import '../models/product.dart';
import '../services/api_service.dart';
import 'package:fl_chart/fl_chart.dart';

class ProductDetailScreen extends StatefulWidget {
  final Product product;

  const ProductDetailScreen({Key? key, required this.product})
    : super(key: key);

  @override
  _ProductDetailScreenState createState() => _ProductDetailScreenState();
}

class _ProductDetailScreenState extends State<ProductDetailScreen> {
  bool showChart = true;

  /// Simple prediction label based on price (dummy logic)
  String getPredictionLabel() {
    if (widget.product.price == null) return 'WAIT';
    // Dummy: buy if price < 1000
    if (widget.product.price! < 1000) return 'BUY NOW';
    return 'GOOD DEAL';
  }

  @override
  Widget build(BuildContext context) {
    final label = getPredictionLabel();

    return Scaffold(
      appBar: AppBar(title: Text(widget.product.name)),
      body: SingleChildScrollView(
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                widget.product.platform.toUpperCase(),
                style: TextStyle(color: Colors.grey),
              ),
              SizedBox(height: 8),
              Text(
                widget.product.name,
                style: Theme.of(context).textTheme.headlineSmall,
              ),
              SizedBox(height: 8),
              Text(
                '₹${widget.product.price?.toStringAsFixed(2) ?? 'N/A'}',
                style: TextStyle(fontSize: 24, fontWeight: FontWeight.bold),
              ),
              SizedBox(height: 16),
              Container(
                padding: EdgeInsets.symmetric(horizontal: 12, vertical: 8),
                decoration: BoxDecoration(
                  color: label == 'BUY NOW'
                      ? Colors.green
                      : label == 'WAIT'
                      ? Colors.orange
                      : Colors.blue,
                  borderRadius: BorderRadius.circular(20),
                ),
                child: Text(
                  label,
                  style: TextStyle(
                    color: Colors.white,
                    fontWeight: FontWeight.bold,
                  ),
                ),
              ),
              SizedBox(height: 16),
              ElevatedButton.icon(
                onPressed: () {
                  ScaffoldMessenger.of(context).showSnackBar(
                    SnackBar(content: Text('Alert feature coming soon!')),
                  );
                },
                icon: Icon(Icons.notifications_active),
                label: Text('Set Price Alert'),
              ),
              SizedBox(height: 16),
              // Chart placeholder (no price history in your current Product model)
              if (widget.product.price != null)
                Container(
                  height: 250,
                  child: LineChart(
                    LineChartData(
                      gridData: FlGridData(show: true),
                      titlesData: FlTitlesData(show: true),
                      borderData: FlBorderData(show: true),
                      lineBarsData: [
                        LineChartBarData(
                          spots: [
                            FlSpot(0, widget.product.price!),
                            FlSpot(1, widget.product.price! * 1.05),
                            FlSpot(2, widget.product.price! * 0.95),
                          ],
                          isCurved: true,
                          color: Colors.blue,
                          barWidth: 3,
                          dotData: FlDotData(show: true),
                        ),
                      ],
                    ),
                  ),
                ),
            ],
          ),
        ),
      ),
    );
  }
}
