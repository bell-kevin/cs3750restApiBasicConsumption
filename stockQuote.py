import requests

def get_stock_quote(symbol, api_key):
    url = f'https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol={symbol}&interval=5min&apikey={api_key}'
    response = requests.get(url)
    data = response.json()
    
    if "Time Series (5min)" in data:
        latest_time = next(iter(data["Time Series (5min)"]))
        latest_data = data["Time Series (5min)"][latest_time]
        return f"Latest quote for {symbol}: {latest_data['1. open']} (Open), {latest_data['4. close']} (Close)"
    else:
        return f"Error: {data.get('Note', 'Invalid stock symbol or API limit reached')}"

def main():
    api_key = 'DL6I6W75AFDIRCDZ'  # Replace with your actual API key
    stock_symbol = input("Enter stock symbol: ")
    quote = get_stock_quote(stock_symbol, api_key)
    print(quote)

if __name__ == "__main__":
    main()
