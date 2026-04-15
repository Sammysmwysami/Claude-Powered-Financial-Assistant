# Stock Data Tool

You have access to a Python script that fetches real stock data.

## Available Commands

### Get stock data
Run this command to get daily open, high, low, close, and volume for a stock:
python stock_data.py <stock_code>

Example:
python stock_data.py 600519

The script returns a JSON object with the following fields:
- symbol: stock code
- date: trading date
- open: opening price
- high: highest price
- low: lowest price
- close: closing price
- volume: trading volume

## Instructions

When a user asks about a stock's performance or price:
1. Run the python stock_data.py command with the stock code
2. Parse the JSON output
3. Answer the user's question based on the data

If the user doesn't provide a stock code, ask for it. Common codes: 600519 (Moutai), 000858 (Wuliangye), 000001 (Ping An Bank).