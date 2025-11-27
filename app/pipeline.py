from app.fetchers.alpha_vantage import fetch_stock
from app.fetchers.coingecko import fetch_crypto
from app.processor import process_stock, process_crypto
from app.anomaly import detect_anomalies
from app.llm_chain_local import generate_summary_local

from app.chart_utils import save_price_chart
from app.report import create_pdf  # make sure you have a simple PDF creator

def run_daily_pipeline():
    print("Fetching data...")
    stock_raw = fetch_stock("AAPL")
    crypto_raw = fetch_crypto("bitcoin")

    print("Processing...")
    stock_df = process_stock(stock_raw)
    crypto_data = process_crypto(crypto_raw)

    print("Detecting anomalies...")
    anomalies = detect_anomalies(stock_df["returns"].dropna())
    print("Anomalies found:", anomalies)

    print("Generating narrative...")
    summary = generate_summary_local(stock_df, crypto_data, anomalies)

    print("Summary generated:\n", summary)

    print("Creating charts and PDF...")
    save_price_chart(stock_df)
    create_pdf(summary, "reports/price_chart.png")

    print("DONE: Report saved → reports/daily_report.pdf")

if __name__ == "__main__":
    run_daily_pipeline()

