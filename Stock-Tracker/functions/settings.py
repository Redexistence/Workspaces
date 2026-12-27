from sqlite3 import OperationalError
from tkinter import Frame, Label, Button, Entry
from tkinter.ttk import Combobox
from functions.universalFunctions import (
    establish_db_connection,
    create_title_for_db,
    get_combobox_values_for_settings,
)


def close_settings(settingsFrame):
    settingsFrame.grid_forget()


def open_settings(root):
    def collect_group_stock_inputs():
        stockGroupName = stockGroupInput.get()
        stocksInGroupNames = [s.strip() for s in stockEntryInput.get().split(',') if s.strip()]
        return stockGroupName, stocksInGroupNames

    def add_stocks_to_groups():
        def create_group_table():
            c = establish_db_connection()
            try:
                c[0].execute(f'''CREATE TABLE {title}
                               (
                               StockGroup,
                               Name
                               )''')
                c[1].commit()
                print(f'{title} group table created')
            except OperationalError:
                print(f'Operational Error: Could not create {title} table, it already exists.')

            try:
                c[0].execute('''CREATE TABLE AllGroups
                               (
                               GroupName,
                               Stocks
                               )''')
                c[1].commit()
                print('AllGroups table created')
            except OperationalError:
                print('Operational Error: Could not create AllGroups table, it already exists.')

            c[1].close()

        def add_values_to_group_table(stockName):
            c = establish_db_connection()
            c[0].execute(f'INSERT INTO {title} VALUES (?, ?)', (title, stockName))
            c[0].execute('INSERT INTO AllGroups VALUES (?, ?)', (title, stockName))
            c[1].commit()
            c[1].close()
            print('Values have been added to AllGroups table.')

        stockGroupName, stocksInGroupNames = collect_group_stock_inputs()
        title = create_title_for_db(str(stockGroupName))

        create_group_table()
        for name in stocksInGroupNames:
            add_values_to_group_table(name)

    def delete_groups():
        stockGroupInputs = collect_group_stock_inputs()
        stockGroupName = create_title_for_db(stockGroupInputs[0])

        c, conn = establish_db_connection()
        try:
            c.execute('DELETE FROM AllGroups WHERE GroupName=?', (stockGroupName,))
            c.execute(f'DROP TABLE IF EXISTS {stockGroupName}')
            conn.commit()
            print(f'{stockGroupName} has been deleted')
        except OperationalError as e:
            print(f'Error deleting group: {e}')
        finally:
            conn.close()

    settingsFrame = Frame(root, borderwidth=2, relief='solid', pady=3)
    settingsFrame.grid(row=2, rowspan=3, column=4, sticky='nsew')

    buttonCloseSavings = Button(settingsFrame, text='X', command=lambda: close_settings(settingsFrame))
    buttonCloseSavings.grid(row=1, column=1)

    settingsTitleLabel = Label(settingsFrame, text='Settings', justify='center', font=('Arial', 16))
    settingsTitleLabel.grid(row=1, column=2, columnspan=2, sticky='nsew')

    stockGroupTitle = Label(settingsFrame, text='Group Name')
    stockGroupTitle.grid(row=2, column=1, sticky='nsew')

    try:
        allGroups = get_combobox_values_for_settings()
    except OperationalError:
        allGroups = []

    stockGroupInput = Combobox(settingsFrame, values=allGroups)
    stockGroupInput.grid(row=2, column=2, columnspan=2, sticky='nsew')

    stockEntryTitle = Label(settingsFrame, text='Stock Names')
    stockEntryTitle.grid(row=3, column=1, sticky='nsew')

    stockEntryInput = Entry(settingsFrame)
    stockEntryInput.grid(row=3, column=2, columnspan=2, sticky='nsew')

    buttonEnterStockGroups = Button(
        settingsFrame, text='Create', activeforeground='magenta', command=add_stocks_to_groups
    )
    buttonEnterStockGroups.grid(row=4, column=3, sticky='nsew')

    buttonDeleteStockGroups = Button(
        settingsFrame, text='Delete', activeforeground='magenta', command=delete_groups
    )
    buttonDeleteStockGroups.grid(row=4, column=1, columnspan=2, sticky='nsew')
