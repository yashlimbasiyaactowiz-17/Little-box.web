import requests
from lxml import html
import sys
import json

from pipeline import (
    getURLproduct,
    insert_product_details_batch,
    update_product_status,
    create_product_details_table
)

sys.stdout.reconfigure(encoding='utf-8')


def getProductDeatils():

    urls = getURLproduct()
    all_data = []

    for url in urls:
        session = requests.Session()
        response = session.get(url)
        tree = html.fromstring(response.content)

        clean_rating = tree.xpath("string(//div[@class='product-rating']//span//text())")
        rating = " ".join(clean_rating.split())

        desc_list = tree.xpath("//div[contains(@class,'cc-accordion-item__content')]//p//text()")
        clean_des = " ".join([d.strip() for d in desc_list if d.strip()])

        specs = {}
        for i in tree.xpath("//div[contains(@class,'spec-item')]"):
            texts = i.xpath(".//p//text()")
            texts = [t.replace("\xa0", " ").strip() for t in texts if t.strip()]
            if len(texts) >= 2:
                specs[texts[0]] = texts[1]

        colors = [
            i.xpath("string(./@aria-label)")
            for i in tree.xpath("//div[contains(@class,'more-colors-grid')]//a")
        ]

        sizes = [
            i.xpath("normalize-space(.)")
            for i in tree.xpath('//div[contains(@class,"option-selector__btns")]//label')
        ]

        product_information = {
            "name": tree.xpath("string(//h1//text())"),
            "sku_id": tree.xpath("string(//span[@class='sku-value']//text())"),
            "price": tree.xpath("string(//div[contains(@class,'price-area')]//span[contains(@class,'current-price')]//text())"),
            "text": tree.xpath("string(//div[contains(@class,'price-area')]//span[@class='inclusive']/text())"),
            "rating": rating,
            "size": sizes,
            "color": colors,
            "description": clean_des,
            "Specification": specs
        }

        row = (
            url,
            product_information["name"],
            product_information["sku_id"],
            product_information["price"],
            product_information["rating"],
            product_information["description"],
            json.dumps(product_information["size"]),
            json.dumps(product_information["color"]),
            json.dumps(product_information["Specification"])
        )

        all_data.append(row)
        update_product_status(url)

    insert_product_details_batch(all_data)
    print(len(all_data))


if __name__ == '__main__':
    create_product_details_table()
    getProductDeatils()