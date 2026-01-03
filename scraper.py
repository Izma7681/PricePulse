import random
import time
import requests
from bs4 import BeautifulSoup
from fake_useragent import UserAgent

ua = UserAgent()


def scrape_real_price(url, platform):
    headers_list = [
        {'User-Agent': ua.chrome},
        {'User-Agent': ua.firefox},
        {'User-Agent': ua.edge},
        {'User-Agent': ua.safari},
        {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'},
    ]

    for attempt in range(3):
        headers = random.choice(headers_list)
        headers['Accept-Language'] = 'en-US,en;q=0.9'

        try:
            response = requests.get(url, headers=headers, timeout=15)

            if response.status_code in [403, 503] or 'captcha' in response.text.lower():
                time.sleep(random.uniform(2, 5))
                continue

            soup = BeautifulSoup(response.content, 'html.parser')

            # ---------- AMAZON ----------
            if platform == "amazon":
                selectors = [
                    'span.a-price-whole',
                    '.a-price-whole',
                ]

                for sel in selectors:
                    price_elem = soup.select_one(sel)
                    if price_elem:
                        price_text = (
                            price_elem.get_text()
                            .replace('₹', '')
                            .replace(',', '')
                            .strip()
                        )
                        price = float(price_text)

                        title_elem = soup.select_one('#productTitle')
                        title = (
                            title_elem.get_text(strip=True)[:100]
                            if title_elem else "Amazon Product"
                        )

                        return price, title

            # ---------- FLIPKART ----------
            elif platform == "flipkart":
                selectors = ['div._30jeq3']

                for sel in selectors:
                    price_elem = soup.select_one(sel)
                    if price_elem:
                        price_text = (
                            price_elem.get_text()
                            .replace('₹', '')
                            .replace(',', '')
                            .strip()
                        )
                        price = float(price_text)

                        title_elem = soup.select_one('span.B_NuCI')
                        title = (
                            title_elem.get_text(strip=True)[:100]
                            if title_elem else "Flipkart Product"
                        )

                        return price, title

        except Exception as e:
            print("Scrape attempt failed:", e)
            continue

    raise Exception("Price not found or blocked")
