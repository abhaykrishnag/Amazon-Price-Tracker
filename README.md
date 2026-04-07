# PriceTracker

PriceTracker is a simple Python script that checks the price of an Amazon product page and sends an email alert when the price drops below a target value.

## What This Project Does

The script:

- Requests the Amazon product page.
- Extracts the product title and current price.
- Compares the current price to a target price set in the code.
- Sends an email alert if the current price is below that target.

This is useful if you want to watch a product and get notified automatically when it becomes cheaper.

## Project Files

- `main.py`: Main script for fetching the Amazon page, parsing price data, and sending the email alert.
- `.env`: Local environment file where you store your email credentials and destination email address.

## Requirements

- Python 3.10 or newer
- Internet connection
- These Python packages:
  - `requests`
  - `beautifulsoup4`
  - `python-dotenv`

## Install Dependencies

Open PowerShell in the `PriceTracker` folder and run:

```powershell
py -m pip install requests beautifulsoup4 python-dotenv
```

If `py` does not work on your system, use:

```powershell
python -m pip install requests beautifulsoup4 python-dotenv
```

## Environment Setup

Create a file named `.env` in the same folder as `main.py`.

Add the following:

```env
MY_EMAIL=your_outlook_email@example.com
MY_PASSWORD=your_email_password
TO_EMAIL=receiver_email@example.com
```

## Important Email Note

This script uses Outlook SMTP:

- Host: `smtp.outlook.com`
- Port: `587`

If your email account uses two-factor authentication, you may need to use an app password instead of your normal email password.

## How To Run

From PowerShell:

```powershell
cd "C:\Users\abhay.HP15S\Downloads\VS Code\Python Projects\PriceTracker"
py main.py
```

Or:

```powershell
python main.py
```

## How It Works

Inside `main.py`, the script uses:

- `PRODUCT_URL` to define which Amazon product to track
- `TARGET_PRICE` to define when an alert should be sent

When you run the script:

1. It loads your email settings from `.env`.
2. It downloads the Amazon product page.
3. It parses the product title and price.
4. It prints the current product name and price.
5. It sends an email only if the price is below `TARGET_PRICE`.

## How To Customize It

You can edit these values in `main.py`:

- Change `PRODUCT_URL` to track a different Amazon product.
- Change `TARGET_PRICE` to set your desired alert threshold.
- Change `REQUEST_TIMEOUT` if you want a different request timeout.

## Example Output

If the price is above the target:

```text
Some Product Name: $49.99
No alert sent. Target price is $25.00.
```

If the price is below the target:

```text
Some Product Name: $19.99
Price alert email sent.
```

## Common Problems

### Missing Environment Variables

If you see an error about missing environment variables, check that your `.env` file exists and includes:

- `MY_EMAIL`
- `MY_PASSWORD`
- `TO_EMAIL`

### Module Not Found

If Python says a package is missing, install dependencies again:

```powershell
py -m pip install requests beautifulsoup4 python-dotenv
```

### Amazon Page Parsing Fails

Amazon sometimes changes page structure, location, pricing format, or blocks scraping requests. If that happens, the script may fail to find the title or price and will need selector updates.

## Notes

- This project currently tracks a single product.
- The script only sends an alert while it is running.
- If you want automatic checks every hour or every day, you can later schedule it with Windows Task Scheduler.
