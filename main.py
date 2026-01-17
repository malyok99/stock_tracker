import sys
import time

import stock

def help_menu():
    print("\nUsage: ./stock [command] [value]")
    print(
    """
commands:
    check [stock_symbol] [value of 0 or 1]
    add [stock_symbol] [drop_percentage]
    remove [stock_symbol]
    edit [stock_symbol] [drop_percentage]
    """)

command_type = {
    "-h": help_menu,
    "add": stock.add_stock,
    "edit": stock.edit_stock,
    "remove": stock.remove_stock,
    "check": stock.check_stock
}

def main():

    while(True):

        stocks = stock.load_stocks()

        # ["IBM", "2", "TSLA", "5"]
        for i in range(0, len(stocks), 2): # skip numbers by setting step of 2
            stock.check_stock(stocks[i], int(stocks[i+1]), 0) # passing stock name and drop_percentage value
            time.sleep(1)

        time.sleep(7200) # 2 hours

if __name__ == "__main__":
    if len(sys.argv) > 1:
        command = sys.argv[1]
        stock_symbols = sys.argv[2].split(',') if len(sys.argv) > 2 else None
        stock_drop_percentage = int(sys.argv[3]) if len(sys.argv) > 3 else 5
        action = command_type.get(command, lambda *args: print("Unknown command"))

        if stock_symbols:
            # Loop over multiple stocks
            for idx, symbol in enumerate(stock_symbols):
                if command == "check":
                    display_type = sys.argv[3] if len(sys.argv) > 3 else 0 # ./stock check IBM 1 - display trading style graph
                    action(symbol, 5, display_type)
                else:
                    action(symbol, stock_drop_percentage)

                # Sleep only if more than 1 stock
                if len(stock_symbols) > 1 and idx < len(stock_symbols) - 1:
                    time.sleep(1)
        else:
            action()
    else:
        main()
