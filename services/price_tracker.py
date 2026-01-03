# services/price_tracker.py
from utils.db_utils import execute_query
import statistics

def get_prediction_label(product_id):
    """Simple ML: predict 'wait/good_deal/buy_now' based on history"""
    query = """
        SELECT price FROM price_history 
        WHERE product_id = %s 
        ORDER BY checked_at DESC LIMIT 20
    """
    history = execute_query(query, (product_id,))
    if len(history) < 3:
        return 'wait'
    
    prices = [float(h['price']) for h in history if h['price']]
    if not prices:
        return 'wait'
    
    avg_price = statistics.mean(prices)
    median_price = statistics.median(prices)
    current_price = prices[0] if prices else avg_price
    
    if current_price < median_price * 0.95:
        return 'buy_now'
    elif current_price < avg_price:
        return 'good_deal'
    else:
        return 'wait'
