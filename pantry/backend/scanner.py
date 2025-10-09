import urllib3
import json
from datetime import datetime

def lookup(gtin):
    url_slug = "https://www.brocade.io/api/items"
    url = f"{url_slug}/{gtin}"
    http = urllib3.PoolManager()
    today = datetime.now().strftime('%Y-%m-%d')
    resp = http.request("GET", url=url, headers={"Content-Type": "application/json"})
    if resp.status == 200:
        product = json.loads(resp.data.decode('utf-8'))
        return {
            "gtin": gtin,
            "name": product['name'],
            "brand": product['brand_name'],
            "scan_date": today,
            "expiration_date": ""
        }
    else:
        print("product not found!")
        return None