import sqlite3
from datetime import datetime
import random
from matplotlib import pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


def collect_time():
    return str(datetime.now())[11:16]


def collect_date():
    return str(datetime.now())[:11]


def collect_and_split_stock(stockInputField):
    raw = stockInputField.get()
    return [s.strip() for s in raw.split(',') if s.strip()]


def collect_and_split_target_price(targetPriceInputField):
    raw = targetPriceInputField.get()
    return [p.strip() for p in raw.split(',') if p.strip()]


def create_title_for_db(name):
    badCharacters = [' ', '&', '.', ',', '/', '(', ')', '-']
    for badCharacter in badCharacters:
        if badCharacter in name:
            name = name.replace(badCharacter, '')
    return name


def establish_db_connection():
    connectionPool = sqlite3.connect('new-data-stocks.db')
    c = connectionPool.cursor()
    return c, connectionPool


def convertPriceToFloat(priceString):
    if isinstance(priceString, tuple):
        priceString = priceString[0]
    return float(str(priceString).replace('$', ''))


def get_all_prices(c, stock):
    title = create_title_for_db(stock)

    c.execute(f'SELECT SearchedBy FROM {title}')
    searchedByTuple = list(c.fetchall())

    searchedByList = []
    for searchedByValue in searchedByTuple:
        if searchedByValue not in searchedByList:
            searchedByList.append(searchedByValue)

    c.execute(f'SELECT Price FROM {title} WHERE Price > -1')
    AllPrices = c.fetchall()

    stockPrice = list(map(convertPriceToFloat, AllPrices))
    priceIndexes = list(range(len(AllPrices)))

    return stockPrice, AllPrices, priceIndexes


def plotGraph(newroot, stock, stockPrice, AllPrices, priceIndexes):
    fig, ax = plt.subplots(figsize=(10, 6))

    for COUNT, PRICES in enumerate(stockPrice):
        if PRICES == max(stockPrice):
            ax.scatter(COUNT, PRICES, s=70, c='magenta')
        else:
            ax.scatter(COUNT, PRICES, s=50, c='blue')

    for count, currentPrice in enumerate(AllPrices):
        if count + 1 >= len(AllPrices):
            break
        if currentPrice > AllPrices[count + 1]:
            ax.plot(
                [priceIndexes[count], priceIndexes[count + 1]],
                [stockPrice[count], stockPrice[count + 1]],
                c='red',
            )
        else:
            ax.plot(
                [priceIndexes[count], priceIndexes[count + 1]],
                [stockPrice[count], stockPrice[count + 1]],
                c='green',
            )

    ax.set_xlabel('Index', fontsize=15)
    ax.set_ylabel('Price', fontsize=15)
    ax.set_title(stock, fontsize=20)

    canvas = FigureCanvasTkAgg(fig, master=newroot)
    canvas.draw()
    canvas.get_tk_widget().grid(row=1, column=1)


def get_combobox_values():
    c, conn = establish_db_connection()
    allStocks = []

    try:
        c.execute('SELECT SearchedBy FROM AllStocks')
        for row in c.fetchall():
            if row[0] and row[0] not in allStocks:
                allStocks.append(row[0])
    except sqlite3.OperationalError:
        pass

    try:
        c.execute('SELECT GroupName FROM AllGroups')
        for row in c.fetchall():
            if row[0] and row[0] not in allStocks:
                allStocks.append(row[0])
    except sqlite3.OperationalError:
        pass

    conn.close()
    return allStocks


def get_combobox_values_for_settings():
    c, conn = establish_db_connection()
    allGroups = []

    try:
        c.execute('SELECT GroupName FROM AllGroups')
        for row in c.fetchall():
            if row[0] and row[0] not in allGroups:
                allGroups.append(row[0])
    except sqlite3.OperationalError:
        pass

    conn.close()
    return allGroups


def change_searchedBy_to_lower(listOfStocksBeingScraped, SearchedByNames):
    for theStock in listOfStocksBeingScraped:
        SearchedByNames.append(theStock.lower())
    return SearchedByNames


def pickStocksToShow(numberOfStocks):
    popularStocks = [
        'AAL', 'AAON', 'AAPL', 'AAT', 'AB', 'ABBV', 'ABCB',
        'ABNB', 'MSFT', 'GOOG', 'GOOGL', 'AMZN', 'BRK-A', 'BRK-B',
        'NVDA', 'TSLA', 'META', 'TSM', 'V', 'XOM', 'UNH', 'JNJ',
        'WMT', 'JPM', 'NVO', 'PG', 'MA', 'LLY', 'CVX', 'HD', 'SBGI',
        'CX', 'JXN', 'GEVO', 'LCID', 'MIRM', 'NNDM', 'TRMD', 'ARDX',
        'OBE', 'SDRL', 'PBF', 'PBT'
    ]
    return list(random.sample(popularStocks, k=numberOfStocks))
