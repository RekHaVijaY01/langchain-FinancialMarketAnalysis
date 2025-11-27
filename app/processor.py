import pandas as pd

def process_stock(data):
    ts = data.get("Time Series (Daily)", {})
    df = pd.DataFrame(ts).T
    df = df.astype(float)
    df.sort_index(inplace=True)
    df["returns"] = df["4. close"].pct_change()
    return df

def process_crypto(data):
    price = data["market_data"]["current_price"]["usd"]
    change = data["market_data"]["price_change_percentage_24h"]
    return {"price": price, "change": change}
