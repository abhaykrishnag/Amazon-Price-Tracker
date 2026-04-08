import os
import re
import smtplib

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv


PRODUCT_URL = (
    "https://www.amazon.com/Resistance-INNELO-Workout-Exercise-Stackable/dp/B092HT8TL2/"
    "ref=sr_1_2?keywords=work%2Bfrom%2Bhome%2Bfitness&pd_rd_r=caad6e53-d0a0-417d-a68f-"
    "ce8f4b163fda&pd_rd_w=qvoAu&pd_rd_wg=s58LM&pf_rd_p=d6dae0b5-d3cf-4be0-8934-83385f36bcc9&"
    "pf_rd_r=A19XTC1PF3S9R4XDW3BE&qid=1647285684&sr=8-2&th=1"
)
TARGET_PRICE = 25.00
REQUEST_TIMEOUT = 15
SMTP_HOST = "smtp.outlook.com"
SMTP_PORT = 587
HEADERS = {
    "Accept-Language": "en-US,en;q=0.9",
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/99.0.4844.51 Safari/537.36"
    ),
}


def load_email_config():
    load_dotenv(".env")
    email_config = {
        "my_email": os.getenv("MY_EMAIL"),
        "my_password": os.getenv("MY_PASSWORD"),
        "to_email": os.getenv("TO_EMAIL"),
    }
    missing_values = [name for name, value in email_config.items() if not value]
    if missing_values:
        missing_names = ", ".join(missing_values)
        raise ValueError(f"Missing required environment variables: {missing_names}")
    return email_config


def fetch_product_page(url):
    response = requests.get(url, headers=HEADERS, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    return response.text


def parse_price(soup):
    price_element = soup.find("span", class_="a-offscreen")
    if price_element is None:
        raise ValueError("Could not find a price element on the page.")

    price_text = price_element.get_text(strip=True)
    price_match = re.search(r"\d[\d,]*\.?\d*", price_text)
    if price_match is None:
        raise ValueError(f"Could not parse price from: {price_text}")

    return float(price_match.group().replace(",", ""))


def parse_product_name(soup):
    title_element = soup.find("span", id="productTitle")
    if title_element is None:
        raise ValueError("Could not find the product title on the page.")
    return " ".join(title_element.get_text().split())


def send_price_alert(email_config, product_name, price, url):
    message = (
        f"Subject: Alert: Amazon Price Tracker\n\n"
        f"{product_name}\n"
        f"is now ${price:.2f}.\n\n"
        f"{url}"
    )

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as connection:
        connection.starttls()
        connection.login(email_config["my_email"], email_config["my_password"])
        connection.sendmail(
            from_addr=email_config["my_email"],
            to_addrs=email_config["to_email"],
            msg=message,
        )


def main():
    email_config = load_email_config()
    website_html = fetch_product_page(PRODUCT_URL)
    soup = BeautifulSoup(website_html, "html.parser")

    product_name = parse_product_name(soup)
    price = parse_price(soup)

    print(f"{product_name}: ${price:.2f}")

    if price < TARGET_PRICE:
        send_price_alert(email_config, product_name, price, PRODUCT_URL)
        print("Price alert email sent.")
    else:
        print(f"No alert sent. Target price is ${TARGET_PRICE:.2f}.")


if __name__ == "__main__":
    main()
