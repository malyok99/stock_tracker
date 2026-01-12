import asciichartpy
import notify2

class color:
    PURPLE = '\033[95m'
    CYAN = '\033[96m'
    DARKCYAN = '\033[36m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

def notify_user(stock, percentage_change):
    notify2.init("Stock Monitor")
    notification = notify2.Notification(
        f"{stock} Alert",
        f"{stock} has dropped by {percentage_change:.2f}% in the last month."
    )
    notification.show()

# ohlcv stands for stock Open,High,Low,Close,Volume

def scale_prices(ohlcv, height):
    prices = [p for d in ohlcv for p in (d["high"], d["low"])]
    p_min, p_max = min(prices), max(prices)

    def scale(p):
        return int((p - p_min) / (p_max - p_min) * (height - 1))

    return scale, p_min, p_max


def empty_canvas(height, width):
    return [[" "] * width for _ in range(height)]

def draw_candle(canvas, scale, candle, x0, width):
    xm = x0 + width // 2

    high = scale(candle["high"])
    low  = scale(candle["low"])
    open_ = scale(candle["open"])
    close = scale(candle["close"])

    # wick
    for y in range(low, high + 1):
        canvas[y][xm] = "│"

    # body
    body = "█" if close >= open_ else "░"
    for y in range(min(open_, close), max(open_, close) + 1):
        for x in range(x0, x0 + width):
            canvas[y][x] = body


def draw_trading_stock_output(stock, percentage_change, ohlcv):
    HEIGHT = 12
    CANDLE_WIDTH = 3
    GAP = 1

    chart_width = len(ohlcv) * (CANDLE_WIDTH + GAP)

    scale, p_min, p_max = scale_prices(ohlcv, HEIGHT)
    canvas = empty_canvas(HEIGHT, chart_width)

    for i, candle in enumerate(ohlcv):
        x0 = i * (CANDLE_WIDTH + GAP)
        draw_candle(canvas, scale, candle, x0, CANDLE_WIDTH)

    print_header(f"Trading Chart - {stock}", chart_width)

    for y in reversed(range(HEIGHT)):
        price = p_min + (p_max - p_min) * y / (HEIGHT - 1)
        print(f"{price:7.2f} ┤{''.join(canvas[y])}")

    print(" " * 8 + "-" * (chart_width + 2))

    draw_date_ruler(
        dates=[d["date"] for d in ohlcv],
        chart_width=chart_width,
        step_factor=(CANDLE_WIDTH + GAP),
    )

    print_monthly_change(percentage_change)

def draw_regular_stock_output(stock, percentage_change, ohlcv):
    prices = [d["close"] for d in ohlcv]
    dates = [d["date"] for d in ohlcv]

    if not prices:
        print("No price data available.")
        return

    WIDEN = 4
    wide_prices = [p for price in prices for p in [price] * WIDEN]
    chart_width = len(wide_prices)

    chart = asciichartpy.plot(
        wide_prices,
        {
            "height": 10,
            "width": chart_width,
            "format": "{:8.2f}",
        },
    )

    print_header(f"Stock Price (Close) — {stock}", chart_width)
    print(chart)
    print(" " * 9 + "-" * (chart_width + 1))

    draw_date_ruler(
        dates=dates,
        chart_width=chart_width,
        step_factor=WIDEN,
    )

    print_monthly_change(percentage_change)

def print_header(title, width):
    #print("-" * (width + 10))
    print(f"\n  {title}")
    print("-" * (width + 10))

def draw_date_ruler(dates, chart_width, step_factor=1, left_pad=10):
    step = max(1, len(dates) // 6)

    ruler = [" "] * chart_width
    labels = []

    for i in range(0, len(dates), step):
        pos = i * step_factor
        if pos >= chart_width:
            break

        ruler[pos] = "│"
        label = dates[i][5:]  # MM-DD
        labels.append((max(0, pos - len(label) // 2), label))

    print(" " * left_pad + "".join(ruler))

    label_line = [" "] * chart_width
    for pos, label in labels:
        for j, ch in enumerate(label):
            if pos + j < chart_width:
                label_line[pos + j] = ch

    print(" " * left_pad + "".join(label_line))

def print_monthly_change(percentage_change):
    color_code = color.RED if percentage_change < 0 else color.GREEN
    print(f"\nMonthly change: {color_code}{percentage_change:.2f}%{color.END}\n")
