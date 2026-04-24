from flask import Flask, jsonify, request

from scripts import ingestion, processing

app = Flask(__name__)
@app.route("/tradinginsight")
def main():
    ticker = request.args.get("symbol")
    data = ingestion.ingest(ticker)
    SMA, SD, RSI = processing.processing(data, 10)
    processedList = {"SMA": SMA.tolist(), "SD": SD.tolist(), "RSI": RSI.tolist()}
    return jsonify(processedList)


if __name__ == "__main__":
    app.run(debug=True)


