import smtplib
import threading
import time
from functions.databaseQuerying import add_to_db, establish_db_connection
from functions.scrapeStock import fetch_stock_data_yf
from functions.universalFunctions import (
    collect_time,
    collect_date,
    collect_and_split_stock,
    collect_and_split_target_price,
    get_combobox_values,
)

autorunValue = False

# Gmail sender and recipient configuration
SENDER_EMAIL = 'stocktrackerwithpython@gmail.com'
SENDER_PASSWORD = 'fpno talo pjko aneq'
RECIPIENT_EMAIL = 'menguo007@gmail.com'


def end_auto_run():
    global autorunValue
    autorunValue = False
    print('Autorun Ended')


def autorun(stockInputField, targetPriceInputField):
    def auto_run_scrape_stock_info(stockBeingScraped, index):
        def send_email_if_price_greater_than_tp(listOfSentEmails):
            try:
                current_time = collect_time()
                current_date = collect_date()

                smtp_server = '.'.join(['smtp', 'gmail', 'com'])
                smtp_port = 587
                smtp_conn = smtplib.SMTP(smtp_server, smtp_port)

                smtp_conn.starttls()
                smtp_conn.login(SENDER_EMAIL, SENDER_PASSWORD)

                email_message = (
                    f'Subject: {stockName} has hit the target\n\n'
                    f'{stockName} has reached your target price of ${listOfTargetPrices[index]} '
                    f'and is currently at {stockPrice}.\n\n'
                    f'Date: {current_date}, Time: {current_time}, Name: {stockName}, Price: {stockPrice}'
                )

                smtp_conn.sendmail(SENDER_EMAIL, RECIPIENT_EMAIL, email_message)
                print(f'Email sent to {RECIPIENT_EMAIL}')
                smtp_conn.quit()

                listOfSentEmails.append(stockName)

            except Exception as e:
                print(f'Email error: {e}')

            print(stockName, stockPrice, listOfTargetPrices[index])

        stockName, stockPrice, _ = fetch_stock_data_yf(stockBeingScraped)

        if stockPrice is None:
            print(f"Could not fetch data for '{stockBeingScraped}'")
            return

        price_float = float(stockPrice.replace('$', ''))

        try:
            target_val = float(listOfTargetPrices[index])
            if target_val > 0 and price_float <= target_val and stockName not in listOfSentEmails:
                print(price_float, target_val)
                send_email_if_price_greater_than_tp(listOfSentEmails)
        except (ValueError, IndexError):
            pass

        current_date = collect_date()
        current_time = collect_time()

        add_to_db(
            SearchedBy=stockBeingScraped,
            name=stockName,
            priceFloat=price_float,
            date=current_date,
            time=current_time,
            targetPrice=0,
        )

        time.sleep(0.1)

    establish_db_connection()

    global autorunValue
    autorunValue = True
    print('AutoRun Activated')

    listOfStocksBeingScraped = collect_and_split_stock(stockInputField)

    if listOfStocksBeingScraped[0].strip().lower() == 'all':
        comboBoxValues = get_combobox_values()
        listOfStocksBeingScraped = list(comboBoxValues)
        listOfTargetPrices = [0 for _ in comboBoxValues]
    else:
        listOfTargetPrices = collect_and_split_target_price(targetPriceInputField)

    listOfSentEmails = []

    while autorunValue:
        print(listOfStocksBeingScraped)
        for index, stockBeingScraped in enumerate(listOfStocksBeingScraped):
            autoRunThread_scrape = threading.Thread(
                target=auto_run_scrape_stock_info, args=(stockBeingScraped, index)
            )
            autoRunThread_scrape.start()
            time.sleep(0.1)

        # Waits 10 minutes (600 seconds) while checking every second if 'End' was clicked
        for _ in range(600):
            if not autorunValue:
                break
            time.sleep(1)
