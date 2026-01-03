// lib/services/api_service.dart
import 'dart:convert';
import 'package:http/http.dart' as http;
import '../config/api_config.dart';
import '../models/product.dart';

class ApiService {
  // =========================
  // GET all products
  // =========================
  static Future<List<Product>> getProducts() async {
    try {
      final response = await http.get(
        Uri.parse(ApiConfig.products),
        headers: {'Content-Type': 'application/json'},
      );

      if (response.statusCode == 200) {
        final List<dynamic> data = json.decode(response.body);

        return data
            .map((json) => Product.fromJson(json))
            .where((p) => p.name.isNotEmpty)
            .toList();
      } else {
        print('❌ Get products failed: ${response.body}');
      }
    } catch (e) {
      print('❌ Products error: $e');
    }
    return [];
  }

  // =========================
  // ADD product
  // =========================
  static Future<Product> addProduct(Map<String, dynamic> productData) async {
    try {
      final response = await http.post(
        Uri.parse(ApiConfig.products),
        headers: {'Content-Type': 'application/json'},
        body: json.encode(productData),
      );

      if (response.statusCode == 201) {
        final Map<String, dynamic> data = json.decode(response.body);

        // 🔒 SAFETY CHECK (avoids Null → int crash)
        if (!data.containsKey('product_id')) {
          throw Exception('Invalid response: product_id missing');
        }

        return Product.fromJson(data);
      } else {
        print('❌ Add product failed: ${response.body}');
        throw Exception('Failed to add product');
      }
    } catch (e) {
      print('❌ Add product error: $e');
      rethrow;
    }
  }

  // =========================
  // DELETE product
  // =========================
  static Future<bool> deleteProduct(int productId) async {
    try {
      final response = await http.delete(
        Uri.parse('${ApiConfig.products}/$productId'),
        headers: {'Content-Type': 'application/json'},
      );

      if (response.statusCode == 200) {
        return true;
      } else {
        print('❌ Delete failed: ${response.body}');
      }
    } catch (e) {
      print('❌ Delete product error: $e');
    }
    return false;
  }
}
