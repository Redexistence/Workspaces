from sqlite3 import OperationalError
from functions.universalFunctions import create_title_for_db, establish_db_connection


def add_to_db(SearchedBy, name, date, time, priceFloat, targetPrice):
    def add_to_all_stocks_db():
        try:
            c[0].execute('''CREATE TABLE AllStocks
                        (
                        SearchedBy,
                        Name,
                        Date,
                        Time,
                        Price
                        )''')
            c[1].commit()
        except OperationalError:
            print('Operational Error: Could not create All Stocks table, it already exists.')

        c[0].execute(
            '''INSERT INTO AllStocks VALUES (?, ?, ?, ?, ?)''',
            (SearchedBy.replace(' ', ''), name, date, time, f'${priceFloat}')
        )
        c[1].commit()

    def add_to_specified_stock_db():
        try:
            c[0].execute(f'''CREATE TABLE {title}
                            (
                            SearchedBy,
                            Name,
                            Date,    
                            Time,
                            Price
                            )''')
            c[1].commit()
        except OperationalError:
            print(f'Operational Error: Could not create {title} table, it already exists.')

        c[0].execute(
            f'''INSERT INTO {title} VALUES (?, ?, ?, ?, ?)''',
            (SearchedBy.replace(' ', ''), name, date, time, f'${priceFloat}')
        )
        c[1].commit()
        print(f'Values have been added to the {title} table')

    def add_to_watchlist_db():
        cursor = c[0]
        connection = c[1]

        try:
            if float(targetPrice) > 0 and priceFloat <= float(targetPrice):
                try:
                    cursor.execute('''CREATE TABLE Watchlist
                        (
                        SearchedBy,
                        Name,
                        Date,
                        Time,
                        Price
                        )''')
                except OperationalError:
                    print('Operational Error: Could not create Watchlist.')

                cursor.execute(
                    '''INSERT INTO Watchlist VALUES (?, ?, ?, ?, ?)''',
                    (SearchedBy.replace(' ', ''), name, date, time, f'${priceFloat}')
                )
                connection.commit()
                print('Stock added to watchlist')

        except OperationalError as e:
            print(f'Operational Error: Could not insert values into the watchlist. ({e})')
        except ValueError:
            print('You did not include a valid target price.')

    c = establish_db_connection()
    title = create_title_for_db(name)
    print(title)

    add_to_all_stocks_db()
    add_to_specified_stock_db()
    add_to_watchlist_db()

    c[1].close()


def add_to_db_for_sectors(sector, name, date, time, priceFloat):
    c = establish_db_connection()
    table_name = sector.replace(' ', '')

    try:
        c[0].execute(f'''CREATE TABLE {table_name}
                        (
                        Name,
                        Date,    
                        Time,
                        Price
                        )''')
        c[1].commit()
    except OperationalError:
        print(f'Operational Error: Could not create {table_name} table, it already exists.')

    c[0].execute(
        f'''INSERT INTO {table_name} VALUES (?, ?, ?, ?)''',
        (name, date, time, f'${priceFloat}')
    )
    c[1].commit()
    c[1].close()
    print(f'Values have been added to the {table_name} database')
