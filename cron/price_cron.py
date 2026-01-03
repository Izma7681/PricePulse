# cron/price_cron.py
from apscheduler.schedulers.background import BackgroundScheduler
from services.price_tracker import get_prediction_label
from cron.scraper import update_price
from utils.db_utils import execute_query

def cron_job():
    products = execute_query("SELECT product_id FROM products")
    for product in products:
        update_price(product['product_id'])

scheduler = BackgroundScheduler()
scheduler.add_job(cron_job, 'interval', hours=1)
scheduler.start()
