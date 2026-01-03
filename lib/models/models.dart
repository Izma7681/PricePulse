// lib/models/models.dart
class PriceHistory {
  final int id;
  final int productId;
  final double? price;
  final DateTime? checkedAt;

  PriceHistory({
    required this.id,
    required this.productId,
    this.price,
    this.checkedAt,
  });

  factory PriceHistory.fromJson(Map<String, dynamic> json) {
    return PriceHistory(
      id: json['id'],
      productId: json['product_id'],
      price: json['price']?.toDouble(),
      checkedAt: json['checked_at'] != null
          ? DateTime.parse(json['checked_at'])
          : null,
    );
  }
}

class Product {
  final int productId;
  final String name;
  final String platform;
  final String url;
  final double? price;
  final List<PriceHistory>? priceHistory;

  Product({
    required this.productId,
    required this.name,
    required this.platform,
    required this.url,
    this.price,
    this.priceHistory,
  });

  factory Product.fromJson(Map<String, dynamic> json) {
    return Product(
      productId: json['product_id'],
      name: json['name'] ?? '',
      platform: json['platform'] ?? '',
      url: json['url'] ?? '',
      price: json['price']?.toDouble(),
      priceHistory: (json['price_history'] as List<dynamic>?)
          ?.map((h) => PriceHistory.fromJson(h))
          .toList(),
    );
  }
}

class Alert {
  final int id;
  final int userId;
  final int productId;
  final double targetPrice;

  Alert({
    required this.id,
    required this.userId,
    required this.productId,
    required this.targetPrice,
  });

  factory Alert.fromJson(Map<String, dynamic> json) {
    return Alert(
      id: json['id'],
      userId: json['user_id'],
      productId: json['product_id'],
      targetPrice: json['target_price'].toDouble(),
    );
  }
}
