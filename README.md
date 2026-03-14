# Forex Glossary Tracker

Script Python qui affiche en temps réel les cours et variations journalières
des principales paires Forex via `yfinance`.

## Installation
```bash
pip install -r requirements.txt
```

## Lancement
```bash
python forex_tracker.py
```

## Exemple de sortie
```
=============================================
  📊 FOREX TRACKER — 14/03/2026 17:20
=============================================
  🔴 EUR/USD    | 1.14233 | -1.04%
  🟢 USD/JPY    | 159.20599 | +0.08%
  🔴 GBP/USD    | 1.32230 | -1.19%
=============================================
```

## Logique macro derrière chaque paire

### EUR/USD
Paire la plus liquide au monde. Influencée principalement par le 
différentiel de taux entre la Fed (USA) et la BCE (Europe).
Si la Fed monte ses taux, le dollar se renforce et EUR/USD baisse.
Les publications NFP (emploi US) du 1er vendredi du mois créent
une forte volatilité sur cette paire.

### USD/JPY
Influencée par l'appétit pour le risque mondial et la politique 
ultra-accommodante de la Bank of Japan (taux proches de 0%).
Le Yen est une valeur refuge : en période de crise, les investisseurs
rachètent du Yen (carry trade unwind) → USD/JPY baisse.

### GBP/USD
Surnommée "Cable". Fragilisée structurellement depuis le Brexit (2016)
qui a créé une incertitude économique durable sur le Royaume-Uni.
Influencée par la Bank of England (BoE) vs Fed, et les données
macroéconomiques UK : inflation, PIB, marché de l'emploi.

## Stack technique
- Python 3
- yfinance
