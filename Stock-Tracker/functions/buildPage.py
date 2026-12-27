from sqlite3 import OperationalError
import threading
from tkinter import Tk, Label, Frame, Entry, Button, END
from tkinter.ttk import Combobox
from functions.scrapeStock import collect_stock_info
from functions.autorunStocks import autorun, end_auto_run
from functions.runAll import run_all_stocks
from functions.showPopularStocks import showPopularStocks
from functions.settings import open_settings
from functions.universalFunctions import get_combobox_values


def build_page(lock):
    def clear_page(targetPriceInputField, stockInputField, stockInformationFrame):
        targetPriceInputField.delete(0, END)
        stockInputField.delete(0, END)
        for widget in stockInformationFrame.winfo_children():
            widget.grid_forget()

    def start_autorun():
        thread = threading.Thread(
            target=autorun, args=(stockInputField, targetPriceInputField), daemon=True
        )
        thread.start()

    root = Tk()
    root.title('Stock Tracker')

    # Frame for popular stocks
    framePopularStocks = Frame(root)
    showPopularStocks(root)
    framePopularStocks.grid(row=1, column=1, sticky='nsew')

    # Frame for headers
    frameHeader = Frame(root, pady=10)
    frameHeader.grid(row=2, column=1, sticky='nsew')

    stockTitleLabel = Label(frameHeader, text='Stocks', foreground='red', font=('Arial', 18))
    stockTitleLabel.grid(row=1, column=1, sticky='nsew')

    targetPriceTitleLabel = Label(frameHeader, text='Target Price', foreground='red', font=('Arial', 18))
    targetPriceTitleLabel.grid(row=2, column=1, sticky='nsew')

    # Frame for input fields
    userInputFrame = Frame(root, pady=10)
    userInputFrame.grid(row=2, column=2, sticky='nsew')

    try:
        comboboxValues = get_combobox_values()
        stockInputField = Combobox(userInputFrame, values=comboboxValues)
    except OperationalError:
        stockInputField = Combobox(userInputFrame)

    stockInputField.grid(row=1, column=1, sticky='nsew')
    stockInputField.bind(
        '<Return>',
        lambda event: collect_stock_info(stockInformationFrame, stockInputField, targetPriceInputField, lock),
    )

    targetPriceInputField = Entry(userInputFrame)
    targetPriceInputField.grid(row=2, column=1, sticky='nsew')
    targetPriceInputField.bind(
        '<Return>',
        lambda event: collect_stock_info(stockInformationFrame, stockInputField, targetPriceInputField, lock),
    )

    # Frame for buttons
    frameButtons = Frame(root, pady=10)
    frameButtons.grid(row=2, column=3, sticky='nsew')

    buttonEnter = Button(
        frameButtons,
        text='Enter',
        activeforeground='magenta',
        font=('Arial', 16),
        command=lambda: collect_stock_info(stockInformationFrame, stockInputField, targetPriceInputField, lock),
    )
    buttonEnter.grid(row=1, column=1, sticky='nsew')

    buttonClear = Button(
        frameButtons,
        text='Clear',
        activeforeground='magenta',
        font=('Arial', 16),
        command=lambda: clear_page(targetPriceInputField, stockInputField, stockInformationFrame),
    )
    buttonClear.grid(row=1, column=2, sticky='nsew')

    buttonRunAll = Button(
        frameButtons,
        text='Run All',
        activeforeground='magenta',
        font=('Arial', 16),
        command=lambda: run_all_stocks(stockInformationFrame, lock),
    )
    buttonRunAll.grid(row=1, column=3, sticky='nsew')

    buttonAutoRun = Button(
        frameButtons,
        text='Auto Run',
        activeforeground='magenta',
        font=('Arial', 16),
        command=start_autorun,
    )
    buttonAutoRun.grid(row=2, column=1, sticky='nsew')

    buttonEndAutoRun = Button(
        frameButtons,
        text='End',
        activeforeground='magenta',
        font=('Arial', 16),
        command=end_auto_run,
    )
    buttonEndAutoRun.grid(row=2, column=2, sticky='nsew')

    buttonSettings = Button(
        frameButtons,
        text='Settings',
        activeforeground='magenta',
        font=('Arial', 16),
        command=lambda: open_settings(root),
    )
    buttonSettings.grid(row=2, column=3, sticky='nsew')

    # Frame for stock information
    stockInformationFrame = Frame(root, bg='black')
    stockInformationFrame.grid(row=3, column=1, columnspan=3, sticky='nsew')

    root.mainloop()
