import threading
from tkinter import Label
from functions.scrapeStock import fetch_stock_data_yf
from functions.universalFunctions import pickStocksToShow


def buildLabels(root, stockInfo, count):
    label = Label(root, text=stockInfo, foreground='green', bg='black', pady=5, padx=4, font=('Arial', 16))
    label.grid(row=1, column=count + 1, sticky='nsew')
    label.bind('<Button-1>', lambda event: showPopularStocks(root))


def showPopularStocks(root):
    def collectStockInfo(stockBeingScraped, count):
        stockName, stockPrice, _ = fetch_stock_data_yf(stockBeingScraped)

        if stockPrice is None:
            stockInfo = f'{stockBeingScraped}: N/A'
        else:
            stockInfo = f'{stockName}: {stockPrice}'

        print(stockInfo)
        buildLabels(root, stockInfo, count)
        return stockInfo

    stocksPicked = pickStocksToShow(numberOfStocks=4)

    for count, stockPicked in enumerate(stocksPicked):
        collectInfoThread = threading.Thread(target=collectStockInfo, args=(stockPicked, count))
        collectInfoThread.start()
