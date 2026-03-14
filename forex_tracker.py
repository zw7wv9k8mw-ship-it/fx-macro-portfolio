import yfinance as yf
from datetime import datetime

PAIRES = {
    "EUR/USD": "EURUSD=X",
    "USD/JPY": "USDJPY=X",
    "GBP/USD": "GBPUSD=X",
}

def get_variation(ticker):
    data = yf.download(ticker, period="2d", interval="1d", progress=False)
    cours_hier = float(data["Close"].iloc[0].iloc[0])
    cours_auj  = float(data["Close"].iloc[1].iloc[0])
    variation  = (cours_auj - cours_hier) / cours_hier * 100
    return cours_auj, variation

def afficher_cours():
    print("=" * 45)
    print(f"  📊 FOREX TRACKER — {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    print("=" * 45)

    for nom, ticker in PAIRES.items():
        cours, variation = get_variation(ticker)
        emoji = "🟢" if variation >= 0 else "🔴"
        print(f"  {emoji} {nom:10} | {cours:.5f} | {variation:+.2f}%")

    print("=" * 45)

if __name__ == "__main__":
    afficher_cours()
