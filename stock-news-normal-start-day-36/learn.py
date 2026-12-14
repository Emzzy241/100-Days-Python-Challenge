# TO trade or manage stocks one naturally needs a bloomberg terminal, to see different information about a stock.
# When relevant information comes up regarding a stock. To subscribe to the bloomber terminal; $24,000

# We wil be DIY our own stock terminal

# uk.tradingview.com. Nasdaq opens at 9:30 AM, New York Time... And 4pm same day.
# Bloomberg terminal and trading view also give you access to the news about a stock we are monitoring.

# A python to help us trade stocks.
# 1. Stock Prices: We probably need an API for this. Over the course of 1 day, did the stock increase/decrease in value. We will also calculate the percentage
# 2. Our API to fetch us some relevant News to understand why a company's stock rose a good percentage
# 3. SMS, messages from Twilio to tell us whether to keep or sell our stock

# Best part of this project is that it is completely up to you on the starting project meant for you

# 71b1bc7ed8ae439196c284c1acb369a3.... For News API
# SB3VV3RW0TAW1GLR... For Stocks API, AlphaVantage


import requests

url = ('https://newsapi.org/v2/everything?'
       'q=Apple&'
       'from=2026-12-14&'
       'sortBy=popularity&'
       'apiKey=MY_NEWS_API_KEY')

response = requests.get(url)

print(response.json())