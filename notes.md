# Social Sentiment Project - Notes

## Python vs C++
- No curly braces `{}` for blocks — use a colon `:` and indentation
- No type declarations in function signatures: `def func(keyword, results):` not `def func(string keyword, int results):`
- No `./file` to run scripts — use `python3 file.py`
- `-V` for version, `-m` to run a module as a script

## Virtual Environments
- Isolates packages per project so versions don't conflict across projects
- Create: `python3 -m venv socialenv`
- Activate: `source socialenv/bin/activate` — you'll see `(socialenv)` in your prompt
- Must be active when installing packages or running the app

## pip
- `pip3 install <package>` — install a package
- `pip3 show <package>` — check if a package is installed and see its version
- `pip3 freeze` — list all installed packages with pinned versions
- `pip3 freeze > requirements.txt` — save all packages to requirements file
- `pip3 install -r requirements.txt` — install everything from requirements file

## .env and Environment Variables
- Store API keys in `.env`, never in code
- `python-dotenv` loads `.env` into the environment
- Access keys with `os.getenv("KEY_NAME")`
- Call `load_dotenv()` before `os.getenv()`

## Flask Basics
- `app = Flask(__name__)` — creates the app; `__name__` tells Flask where to find files
- `@app.route('/path')` — decorator that maps a URL to a function
- Routes must be defined BEFORE `app.run()`
- `app.run(debug=True)` — starts the server with auto-reload and verbose output
- `jsonify()` — converts Python lists/dicts to a JSON HTTP response
- Wrap everything in `if __name__ == "__main__":` so it only runs when executed directly

## Requests Library
- `requests.get(url)` — makes an HTTP GET request
- `.json()` — parses the JSON response into a Python dict/list

## f-strings
- Build strings with variables: `f"https://api.com?q={keyword}&key={API_KEY}"`

## Dictionaries and Lists
- Access dict values by key: `article["title"]` not `article.title`
- Build a list of dicts to return multiple structured results:
  ```python
  collection = []
  collection.append({"title": title, "score": compound})
  return collection
  ```

## VADER Sentiment
- Import: `from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer`
- `analyzer.polarity_scores(text)` returns `{"neg", "neu", "pos", "compound"}`
- `compound` is the overall score: -1 (negative) to +1 (positive)

## Project Structure
```
app.py              # Flask app, routes, entry point
services/
  ingestion.py      # Fetches data from NewsAPI
  processing.py     # Runs sentiment analysis
.env                # API keys (never commit this)
requirements.txt    # Pinned dependencies
```
