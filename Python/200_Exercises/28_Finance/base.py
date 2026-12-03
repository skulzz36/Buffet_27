#Run "pip install yfinance" in a terminal

import yfinance as yf

Symbol = input("please enter a ticker symbol: ")

tickers = ["RBLX", "COST", "META", "AMZN", "BBY", "M", "BBWI", "NKE","NFLX", "MCD"]

for num in range (0,10):
    stock = yf.Ticker(tickers[num])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info

    print(info["longName"])
    print(info["website"])
    print(tickers[num] + " Current Price:", current_price)