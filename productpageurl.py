import requests
from pipeline import getURLpending, create_product_table, insert_product_batch
from lxml import html
import json
import os
from concurrent.futures import ThreadPoolExecutor


HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


# ---------------- THREAD WORKER ----------------
def scrape_single(base_url, name):

    session = requests.Session()
    session.headers.update(HEADERS)

    page = 1
    collected = []

    os.makedirs("product_pages", exist_ok=True)

    safe_name = name.replace(" ", "_").replace("/", "")

    while True:

        url = f"{base_url}?page={page}"
        print(f"Scraping: {url}")

        retry = 0

        while retry < 3:
            try:
                response = session.get(url, timeout=15)

                if response.status_code != 200:
                    retry += 1
                    continue

                tree = html.fromstring(response.content)

                scripts = tree.xpath('//script[@type="application/ld+json"]/text()')

                if len(scripts) < 2:
                    retry += 1
                    print("Retry JSON...", url)
                    continue

                data = json.loads(scripts[1])
                items = data.get("itemListElement", [])

                # 🛑 REAL STOP CONDITION
                if not items:
                    print(f"End reached at page {page}")
                    return collected

                # ✅ SAVE PAGE
                filepath = f"product_pages/{safe_name}_page{page}.json"

                if not os.path.exists(filepath):   # avoid overwrite
                    with open(filepath, "w", encoding="utf-8") as f:
                        json.dump(data, f, indent=4, ensure_ascii=False)

                print(f"Saved Page {page} | Items: {len(items)}")

                # ✅ COLLECT
                for item in items:
                    title = item.get("item", {}).get("name")
                    link = item.get("item", {}).get("url")

                    if title and link:
                        collected.append((title, link))

                page += 1
                break

            except Exception as e:
                retry += 1
                print("Retry Error:", e)

        else:
            print("Skipping page:", url)
            page += 1   # skip but continue

    return collected


# ---------------- MAIN SCRAPER ----------------
def getPageURL():

    pendingURL = getURLpending()
    all_products = []

    with ThreadPoolExecutor(max_workers=5) as executor:
        results = executor.map(lambda x: scrape_single(x[0], x[1]), pendingURL)

    for res in results:
        all_products.extend(res)

    # ✅ REMOVE DUPLICATES
    unique_products = list(set(all_products))

    print(f"\nRaw: {len(all_products)} | Unique: {len(unique_products)}")

    return unique_products


# ---------------- MAIN ----------------
if __name__ == '__main__':

    create_product_table()

    data = getPageURL()

    print(f"\nFinal Insert Count: {len(data)}")

    insert_product_batch(data)