import sys
import time

import stock


command_type = {
    "add": stock.add_stock,
    "edit": stock.edit_stock,
    "remove": stock.remove_stock,
    "check": stock.check_stock
}


def main():

    while(True):

        stocks = _stock.load_stocks()

        # ["IBM", "2", "TSLA", "5"]
        for i in range(0, len(stocks), 2): # skip numbers by setting step of 2
            _stock.check_stock(stocks[i], int(stocks[i+1])) # passing stock name and drop_percentage value
            time.sleep(1)

        time.sleep(300) # 5 min


if __name__ == "__main__":

    if len(sys.argv) > 1:

        command = sys.argv[1]
        stock_symbol = sys.argv[2].split(',') if len(sys.argv) > 2 else None
        stock_drop_percentage = sys.argv[3] if len(sys.argv) > 3 else 5
        action = command_type.get(command, lambda stock: print("Unknown command"))

        if stock_symbol:
            if isinstance(stock_symbol, list):
                for stock in stock_symbol:
                    if command == "check":
                        display_type = sys.argv[3] if len(sys.argv) > 3 else 0 # ./stock check IBM 1 - display trading style graph
                        action(stock, 5, display_type)
                    else:
                        action(stock, stock_drop_percentage)
                    time.sleep(1)
            else:
                action(stock_symbol)
        else:
            action(None)
    else:
        main()
