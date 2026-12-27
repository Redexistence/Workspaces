import threading
from functions.databaseQuerying import add_to_db, establish_db_connection
from functions.scrapeStock import create_stock_info_labels, fetch_stock_data_yf
from functions.universalFunctions import collect_time, collect_date


def run_all_stocks(root, lock):
    def get_all_saved_stocks():
        c = establish_db_connection()
        try:
            c[0].execute('SELECT SearchedBy FROM AllStocks')
            allStocksTuple = c[0].fetchall()
        finally:
            c[1].close()

        unique_stocks = []
        for row in allStocksTuple:
            ticker = row[0]
            if ticker and ticker not in unique_stocks:
                unique_stocks.append(ticker)

        return unique_stocks

    def run_all_scrape_stocks(index, stockBeingScraped):
        stockName, stockPrice, stockPreviousClosingPrice = fetch_stock_data_yf(stockBeingScraped)

        if stockPrice is None:
            print(f'{stockBeingScraped} not found via yfinance')
            return

        print(stockName, stockPrice)

        create_stock_info_labels(root, stockName, stockPrice, stockPreviousClosingPrice, index)

        current_time = collect_time()
        current_date = collect_date()

        add_to_db(
            SearchedBy=stockBeingScraped,
            name=stockName,
            priceFloat=float(stockPrice.replace('$', '')),
            date=current_date,
            time=current_time,
            targetPrice=0,
        )

    lock.acquire()
    try:
        comboBoxValues = get_all_saved_stocks()

        for index, stockBeingScraped in enumerate(comboBoxValues):
            print(stockBeingScraped)
            scrape_stock_info_thread = threading.Thread(
                target=run_all_scrape_stocks, args=(index, stockBeingScraped)
            )
            scrape_stock_info_thread.start()
    finally:
        if lock.locked():
            lock.release()
