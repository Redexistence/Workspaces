# Stock Tracker

**Hello Garry!**

Stock Tracker helps with your day-to-day trading by allowing you to easily track and model stock prices so you can buy at the right time. Gathered data is saved to a local database table, and live prices are displayed in the Tkinter window. If a stock drops to or below your target price, it is automatically saved to a **Watchlist** table so you know right away.

---

## Instructions
* Run `main.py`
* Input the ticker symbol of the stock (e.g., `AAPL`, `TSLA`) or select it from the drop-down menu
* Input a target price you would like the stock to reach
* Click the **Enter** button or press **Enter** on your keyboard

### Output
* The current time, stock name, price, and previous closing price appear in the Tkinter window
* The stock information, date, and time are saved to `new-data-stocks.db`
* Price history charts can be viewed by clicking the stock's name in the results table

---

## Using Auto Run Feature
* Input one or more stock tickers (separated by commas) or select from the drop-down menu
* Input matching target prices
* Press the **Auto Run** button
* Click the **End** button to stop the Auto Run thread

### Output
* Your selected stocks are checked every 10 minutes. If a stock's price drops to or below your target price, an alert email is sent to **menguo007@gmail.com**.

### Auto Running All Stocks
* Type `all` into the Stocks input field
* Click the **Auto Run** button
* All stocks saved in the `AllStocks` table in `new-data-stocks.db` will be updated automatically

> **NOTE:** You can still look up other stocks while Auto Run is active.  
> **NOTE:** Email alerts are sent from `stocktrackerwithpython@gmail.com` via Gmail SMTP using a Google App Password.

---

## Using Run All Feature
* Click **Run All**
* All previously searched stocks saved in `new-data-stocks.db` are fetched and displayed in the GUI, and the new prices are saved to the database

> **NOTE:** Once started, Run All runs until all saved stocks finish updating.

---

## Creating & Searching Stock Portfolios
* Click the **Settings** button
* Enter a name in the **Group Name** field
* Enter comma-separated stock tickers in the **Stock Names** field and click **Create**
* To view your portfolio later, type or select the Group Name in the main **Stocks** field and press **Enter**

---

## Searching by Sectors
* Type `s tech`, `s real estate`, or `s finance` into the Stocks input field
* Leave the Target Price field empty and click **Enter**
* A predefined list of popular stocks in that sector is displayed and saved to the database

---

## Viewing Graphs
* Click any stock name in the results table to open a price history chart pulled from `new-data-stocks.db`
* Standard price points appear in **blue**, and the highest recorded price appears in **pink**
* Price increases are connected with a **green** line, and price decreases are connected with a **red** line

> **NOTE:** Graphs only plot data collected during your manual searches or Auto Run sessions.

---

## Under the Hood
* **Tkinter** for the desktop GUI
* **yfinance** for fetching live stock prices and company names
* **SQLite3** for local database storage (`new-data-stocks.db`)
* **Matplotlib** for plotting stock price charts
* **smtplib** for sending target-price email alerts to **menguo007@gmail.com**
* **threading** & **datetime** for concurrent lookups and timestamps
