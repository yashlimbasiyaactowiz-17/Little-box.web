import requests
from lxml import html
import sys 
from urllib.parse import urljoin
from pipeline import create_table, insert_page
sys.stdout.reconfigure(encoding='utf-8')


create_table()
def getPageURL():

    cookies = {
        'localization': 'IN',
        '_shopify_y': 'ca60f75c-c8ab-4fdd-9d18-40c5bd752829',
        '_shopify_s': '1f7cf9a6-091f-498b-9d44-3bd8cd6cef0c',
        '_shopify_analytics': ':AZ2FScHjAAEAbXVevItab2rB6fbIThCJaDQV9jQ-GyIUbR231n8BqQxcOOnAEu_ymlwyaCoMMRwcDtL34t8hDbafr4IR2yr5YAI9xU6AqyPkp22ZrIDsZ3r7s6mj3Dq3imK3sO7PPKF8E3ox:',
        '_gcl_au': '1.1.89332157.1776057709',
        '_clck': 'wu53km%5E2%5Eg56%5E0%5E2294',
        'cart': 'hWNAxsvh7mdqQFrS5qmdjciy%3Fkey%3D0b12e02d5aa48fb96322f0eaa6f4faba',
        '_fbp': 'fb.1.1776057722934.84604088492636608',
        '_scid': 'A6n1jct9JoRcV28QzXBo2we-sQJd9XOQ',
        'fastrr_uuid': '2ab63ddb-c860-4f06-b202-b1b7807e1143',
        'fastrr_usid': '2ab63ddb-c860-4f06-b202-b1b7807e1143-1776057730598',
        'refb': '50ce2236-4662-41a7-aa80-1da9ab6a6271',
        'isMultiChannel': 'true',
        'fastrrUserIdEventTriggered': '1',
        '_ks_scriptVersionChecked': 'true',
        '_shopify_marketing': ':AZ2FScHjAAEAQ_cPH9RBMeqi20Yfo3jbsJ_mZ4z5w2fOxB8QRfEZLQikMhbpwEEMJ16Jxgz2ORKZPa2bEUNzhERhMON5MCJv3YrKxbgM2e1GH16p71K6WJoPwMY19knxNgHNCPfDWIv7Ty7rOnbb0adASPA4:',
        'bspdUniqueImpression-3580704495755264-50ce2236-4662-41a7-aa80-1da9ab6a6271': 'true',
        'fastrr_seller_config': '{"status":true,"data":{"eventsEnabled":false,"accountPageEnabled":false,"popupConfigList":null}}',
        'nitrox': '9de4cc81-368b-4c40-a3d6-71790cfcd69d',
        'biscuit-id': 'biscuit_ec205d89-6528-4121-a87e-9d43bd179f45',
        'bspdLastVisitedCollection': '503189471519',
        '_gid': 'GA1.2.606833073.1776057823',
        'bspd_cart_created_at': '1776057971526',
        'fastrrPrefetchTriggered': '1',
        'ssid': '16531a4f-a185-4013-8e9c-3bfbc55e041f',
        '_ga_H5J1Q3BE42': 'GS2.1.s1776057721$o1$g1$t1776058024$j15$l0$h0',
        '_ga_LNMXSWXNN8': 'GS2.1.s1776057716$o1$g1$t1776058026$j12$l0$h1341668964',
        '_clsk': 'zpto9d%5E1776058029417%5E5%5E1%5El.clarity.ms%2Fcollect',
        '_scsrid_r': '',
        '_ga': 'GA1.2.69097073.1776057717',
        '_scid_r': 'Dyn1jct9JoRcV28QzXBo2we-sQJd9XOQiGh1HUqTymD3XMir191gGEDFvXUoKYblidQ6rAu9yrc',
        '_scida': 'MRPKYPdcyKvX3WAYQMW9dSgphuWJ2OY7',
        '_uetsid': 'bd884e8036f811f1b5c169e0b397ca4b',
        '_uetvid': 'bd8c6cf036f811f1b1b88dcf2f9181a4',
        'kiwi-sizing-token': 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzaWQiOiIwMWZiYzA4OS05NGUwLTRiZjQtYTcyYi05YzVjZTM1NjgxNGQiLCJpYXQiOjE3NzYwNTgwNDksImV4cCI6MTc3NjA2MTY0OX0.j-a_uLjxXynTJB0GuVRMok6aiUORRBbVQqDk-Xlr9l4',
        '_shopify_essential': ':AZ2FSb-8AAEAn9tGAbUiyEI9wnB-sR3HTDQZcNdO6hB7sHmhAAS62c_gYlPbJJs8ZhmkTzqTlX2bgfGURAZKUPlBiAymfbB-3uUMXzZOI7oV4jfL_q5YXUouuaqpoWsGmetPhwgYdPNxSi_raBTEzWU-dqwxngXDX9Dmss-d9Mt6IbiQSN8xsKBSN6AdSCmglGyOv4DCdsQ2msLV5b77RpsDxX1x2o2QuYyddvXfsgGwilYTe4-uwC7AGvFQeKueVwbDcMuXxN_FLJzaprehzQ4fYxzWhwA0ohEoTEfF4l0BmJkAYpuxgCv-dn6bMlHxfNnupIhTZLiEVSPiBfDA9b8fiwQBf_ssbDTeMzemhqYDPyS1Aqj0P7qUAXahLi5qNmy3roTTTlWzw6P-VH_zeKxszIk352GCjgS1P1MtY2_euWdxoH-PikL7VMqKyV5n7Bz09eKib7jdsX78GRCSoOVT8cCHvfzxG1MOYx95dRtvlbwclyktneB4R9nxwseOIqu0xbhP2wTruyYT5CR_HTqjxhZGKNZacivfZjw6XihLkVEDrntiLIM7xOe4eCbyULRaQ4I90_-k05DX-9GM1BwjtUFJ-0117bhNLLl4kl0G53ytTtUl3Weos_CWyTx58Czi0MliFgX2f91vEZIaWW1RcmAfdQwPjfW1PXUigQZHXClC:',
    }

    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'accept-language': 'en-US,en;q=0.9',
        'cache-control': 'max-age=0',
        'if-none-match': '"page_cache:60469575837:IndexController:9a91c5cca5c7ac9a150bd9272b80b36a"',
        'priority': 'u=0, i',
        'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Google Chrome";v="146"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'document',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'same-origin',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
        # 'cookie': 'localization=IN; _shopify_y=ca60f75c-c8ab-4fdd-9d18-40c5bd752829; _shopify_s=1f7cf9a6-091f-498b-9d44-3bd8cd6cef0c; _shopify_analytics=:AZ2FScHjAAEAbXVevItab2rB6fbIThCJaDQV9jQ-GyIUbR231n8BqQxcOOnAEu_ymlwyaCoMMRwcDtL34t8hDbafr4IR2yr5YAI9xU6AqyPkp22ZrIDsZ3r7s6mj3Dq3imK3sO7PPKF8E3ox:; _gcl_au=1.1.89332157.1776057709; _clck=wu53km%5E2%5Eg56%5E0%5E2294; cart=hWNAxsvh7mdqQFrS5qmdjciy%3Fkey%3D0b12e02d5aa48fb96322f0eaa6f4faba; _fbp=fb.1.1776057722934.84604088492636608; _scid=A6n1jct9JoRcV28QzXBo2we-sQJd9XOQ; fastrr_uuid=2ab63ddb-c860-4f06-b202-b1b7807e1143; fastrr_usid=2ab63ddb-c860-4f06-b202-b1b7807e1143-1776057730598; refb=50ce2236-4662-41a7-aa80-1da9ab6a6271; isMultiChannel=true; fastrrUserIdEventTriggered=1; _ks_scriptVersionChecked=true; _shopify_marketing=:AZ2FScHjAAEAQ_cPH9RBMeqi20Yfo3jbsJ_mZ4z5w2fOxB8QRfEZLQikMhbpwEEMJ16Jxgz2ORKZPa2bEUNzhERhMON5MCJv3YrKxbgM2e1GH16p71K6WJoPwMY19knxNgHNCPfDWIv7Ty7rOnbb0adASPA4:; bspdUniqueImpression-3580704495755264-50ce2236-4662-41a7-aa80-1da9ab6a6271=true; fastrr_seller_config={"status":true,"data":{"eventsEnabled":false,"accountPageEnabled":false,"popupConfigList":null}}; nitrox=9de4cc81-368b-4c40-a3d6-71790cfcd69d; biscuit-id=biscuit_ec205d89-6528-4121-a87e-9d43bd179f45; bspdLastVisitedCollection=503189471519; _gid=GA1.2.606833073.1776057823; bspd_cart_created_at=1776057971526; fastrrPrefetchTriggered=1; ssid=16531a4f-a185-4013-8e9c-3bfbc55e041f; _ga_H5J1Q3BE42=GS2.1.s1776057721$o1$g1$t1776058024$j15$l0$h0; _ga_LNMXSWXNN8=GS2.1.s1776057716$o1$g1$t1776058026$j12$l0$h1341668964; _clsk=zpto9d%5E1776058029417%5E5%5E1%5El.clarity.ms%2Fcollect; _scsrid_r=; _ga=GA1.2.69097073.1776057717; _scid_r=Dyn1jct9JoRcV28QzXBo2we-sQJd9XOQiGh1HUqTymD3XMir191gGEDFvXUoKYblidQ6rAu9yrc; _scida=MRPKYPdcyKvX3WAYQMW9dSgphuWJ2OY7; _uetsid=bd884e8036f811f1b5c169e0b397ca4b; _uetvid=bd8c6cf036f811f1b1b88dcf2f9181a4; kiwi-sizing-token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzaWQiOiIwMWZiYzA4OS05NGUwLTRiZjQtYTcyYi05YzVjZTM1NjgxNGQiLCJpYXQiOjE3NzYwNTgwNDksImV4cCI6MTc3NjA2MTY0OX0.j-a_uLjxXynTJB0GuVRMok6aiUORRBbVQqDk-Xlr9l4; _shopify_essential=:AZ2FSb-8AAEAn9tGAbUiyEI9wnB-sR3HTDQZcNdO6hB7sHmhAAS62c_gYlPbJJs8ZhmkTzqTlX2bgfGURAZKUPlBiAymfbB-3uUMXzZOI7oV4jfL_q5YXUouuaqpoWsGmetPhwgYdPNxSi_raBTEzWU-dqwxngXDX9Dmss-d9Mt6IbiQSN8xsKBSN6AdSCmglGyOv4DCdsQ2msLV5b77RpsDxX1x2o2QuYyddvXfsgGwilYTe4-uwC7AGvFQeKueVwbDcMuXxN_FLJzaprehzQ4fYxzWhwA0ohEoTEfF4l0BmJkAYpuxgCv-dn6bMlHxfNnupIhTZLiEVSPiBfDA9b8fiwQBf_ssbDTeMzemhqYDPyS1Aqj0P7qUAXahLi5qNmy3roTTTlWzw6P-VH_zeKxszIk352GCjgS1P1MtY2_euWdxoH-PikL7VMqKyV5n7Bz09eKib7jdsX78GRCSoOVT8cCHvfzxG1MOYx95dRtvlbwclyktneB4R9nxwseOIqu0xbhP2wTruyYT5CR_HTqjxhZGKNZacivfZjw6XihLkVEDrntiLIM7xOe4eCbyULRaQ4I90_-k05DX-9GM1BwjtUFJ-0117bhNLLl4kl0G53ytTtUl3Weos_CWyTx58Czi0MliFgX2f91vEZIaWW1RcmAfdQwPjfW1PXUigQZHXClC:',
    }

    response = requests.get('https://littleboxindia.com/', cookies=cookies, headers=headers)

    # print(response.status_code)
    # print(response.text[:1000])   

    tree = html.fromstring(response.text)
    seen_urls = set()

    for li in tree.xpath("//*[@id='main-nav']//ul/li"):

        title = li.xpath('./a/text()')
        href = li.xpath('./a/@href')

        title = title[0].strip() if title else None
        href = href[0] if href else None

        if not href:
            continue

        # Parent case (#)
        if href == '#':
            child_links = li.xpath('.//ul//li//a/@href')
            if child_links:
                href = child_links[0]

        full_url = urljoin('https://littleboxindia.com/', href)

        if full_url not in seen_urls:
            seen_urls.add(full_url)
            print(title, "=>", full_url)

            insert_page(title, full_url)    


if __name__ == '__main__':
    getPageURL()
