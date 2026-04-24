# Trading Insights Project - Notes

## pandas
- A library for working with tabular data — think of a DataFrame as a spreadsheet in code
- `pd.DataFrame(dict)` — creates a DataFrame from a dict; keys become column names
- `.T` — transposes the DataFrame (flips rows and columns)
- Access a single column: `df["column_name"]` — returns a Series
- A **Series** is a single column of a DataFrame, like a list but with pandas methods

## numpy
- Fast math on arrays; pandas uses it under the hood
- Not needed directly for SMA, std dev, or RSI — pandas handles all three

## Rolling Calculations (pandas)
- `.rolling(window=N)` — creates a sliding window of the last N rows
- `.rolling(window=N).mean()` — Simple Moving Average (SMA)
- `.rolling(window=N).std()` — Standard Deviation
- Order matters: compute the values first, then call `.rolling()` on the result

## Statistical Concepts
- **SMA (Simple Moving Average)** — average close price over N days; smooths noise to reveal trend
- **Standard Deviation** — measures how spread out prices are; high = volatile, low = stable
- **RSI (Relative Strength Index)** — momentum indicator, value between 0–100
  - Above 70: overbought (may drop)
  - Below 30: oversold (may bounce)
  - Formula: `RSI = 100 - (100 / (1 + (avg_gain / avg_loss)))`

## Computing RSI
- `.diff()` — day-over-day difference for each row in a Series
- `.clip(lower=0)` — keeps only positive values (gains), zeros out negatives
- `.clip(upper=0)` — keeps only negative values (losses), zeros out positives
- `.abs()` — converts losses to positive so the RSI formula works correctly
- Chain order: `.diff()` → `.clip()` → `.rolling(window=N).mean()`

## Alpha Vantage API
- Free tier uses `TIME_SERIES_DAILY` — no interval parameter needed
- URL format: `https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol=AAPL&apikey=KEY`
- Response is a nested dict — top-level key `"Time Series (Daily)"` holds the price data
- Each date entry has keys: `"1. open"`, `"2. high"`, `"3. low"`, `"4. close"`, `"5. volume"`
- Index data (SPX) requires a premium subscription

## Flask Query Parameters
- Import `request` from Flask to read URL parameters
- `request.args.get("symbol")` reads `?symbol=AAPL` from the URL
- Pass the value down to other functions as a normal argument
- `requests` (the HTTP library) and `request` (Flask's object) are different — don't confuse them

## Type Conversion
- Alpha Vantage returns all values as strings in JSON
- Must cast to float before math: `series.astype(float)`
- Do this immediately after selecting the column, before any calculations

## Separation of Concerns
- ingestion.py: fetch raw data, return parsed dict — nothing else
- processing.py: convert to DataFrame, cast types, run calculations
- app.py: handle HTTP, read parameters, call the other modules, return JSON
- `load_dotenv()` only needs to be called once — where the API key is used

## Interpreting the Output (example: TSLA)
- SMA ~$416: average price over the window period
- SD ~$36 (8.5% of price): high volatility — TSLA swings widely
- RSI ~53: neutral momentum, no strong buy or sell signal
- Compare SD as a % of SMA across stocks to gauge relative volatility

## Project Structure
```
app.py              # Flask app, routes, entry point
scripts/
  ingestion.py      # Fetches data from Alpha Vantage, returns parsed dict
  processing.py     # Converts to DataFrame, computes SMA, SD, RSI
.env                # API keys (never commit this)
requirements.txt    # Pinned dependencies
```