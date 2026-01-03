class Product {
  final int productId;
  final String name;
  final String platform;
  final String url;
  final double? price;
  final List<PriceHistory>? priceHistory;
  final String? prediction;

  Product({
    required this.productId,
    required this.name,
    required this.platform,
    required this.url,
    this.price,
    this.priceHistory,
    this.prediction,
  });

  factory Product.fromJson(Map<String, dynamic> json) {
    return Product(
      productId: json['product_id'] as int,
      name: json['name'] ?? '',
      platform: json['platform'] ?? '',
      url: json['url'] ?? '',
      price: (json['price'] != null)
          ? double.tryParse(json['price'].toString())
          : null,
      priceHistory: (json['price_history'] as List<dynamic>?)
          ?.map((h) => PriceHistory.fromJson(h))
          .toList(),
      prediction: json['prediction'] as String?,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      "product_id": productId,
      "name": name,
      "platform": platform,
      "url": url,
      "price": price,
      "prediction": prediction,
    };
  }
}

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
