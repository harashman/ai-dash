#!/usr/bin/env python3
"""
Data fetchers for AI/Economic Dashboard
When network is available, run these to update metrics
"""

# Note: This requires network access. 
# Current environment has network disabled, so this is a template.

FETCH_INSTRUCTIONS = """
DATA SOURCE GUIDE
=================

1. FRED (Federal Reserve Economic Data)
   - API Key: Get free at https://fred.stlouisfed.org/docs/api/api_key.html
   - Series we need:
     * LNS11300060 (Prime-age labor force participation)
     * CES6054000002 (Tech sector hours)
   - Command: curl "https://api.stlouisfed.org/fred/series/observations?series_id=LNS11300060&api_key=YOUR_KEY&file_type=json"

2. BLS (Bureau of Labor Statistics)  
   - API: https://www.bls.gov/developers/
   - Series needed:
     * OEUS000000015125200000003 (Software developers)
   - Registration required (free)

3. Model Benchmarks (Manual Collection)
   - SWE-bench: https://www.swebench.com → check leaderboard
   - GPQA: Check model cards (Anthropic, OpenAI announcements)
   - FrontierMath: https://epoch.ai/frontiermath
   
4. Pricing Data (Manual Collection)
   - Claude: https://www.anthropic.com/pricing
   - OpenAI: https://openai.com/pricing
   - Track: cost per 1M tokens for Sonnet-equivalent quality

5. Geopolitical (Manual Tracking)
   - Taiwan: https://www.mnd.gov.tw (Taiwan MoD, Chinese version has more detail)
   - Chip exports: SEMI reports (quarterly)

6. Market Data
   - Company valuations: Yahoo Finance, Google Finance
   - Calculate AI market cap: NVDA + MSFT + GOOGL + private (Anthropic, OpenAI)

AUTOMATION SCRIPT WHEN NETWORK AVAILABLE:
"""

# Example FRED fetcher (requires network + API key)
FRED_FETCHER_CODE = '''
import requests
import json
from datetime import datetime

def fetch_fred_series(series_id, api_key):
    """Fetch data from FRED API"""
    url = f"https://api.stlouisfed.org/fred/series/observations"
    params = {
        "series_id": series_id,
        "api_key": api_key,
        "file_type": "json",
        "sort_order": "desc",
        "limit": 100  # Get last 100 observations
    }
    
    response = requests.get(url, params=params)
    data = response.json()
    
    return data["observations"]

# Usage
API_KEY = "your_key_here"
lfpr_data = fetch_fred_series("LNS11300060", API_KEY)

# Add to tracker
for obs in lfpr_data:
    tracker.add_datapoint(
        "prime_age_lfpr",
        obs["date"],
        float(obs["value"]),
        notes="FRED auto-fetch"
    )
'''

# Example benchmark scraper (requires network)
BENCHMARK_SCRAPER_CODE = '''
import requests
from bs4 import BeautifulSoup
from datetime import datetime

def scrape_swebench():
    """Scrape SWE-bench leaderboard"""
    # Note: This is illustrative - actual scraping needs to match site structure
    url = "https://www.swebench.com"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Find Claude's score (site-specific parsing needed)
    # This is a template - adjust based on actual HTML structure
    scores = {}
    
    # Parse and return
    return scores

# Manual entry is often easier for benchmarks
# Check announcements and add manually:
tracker.add_datapoint(
    "swe_bench",
    "2025-01-15",
    72.5,  # Example: Claude 3.7 Sonnet score
    notes="From Anthropic blog post"
)
'''

# Example market data fetcher
MARKET_DATA_CODE = '''
import yfinance as yf
from datetime import datetime

def calculate_ai_marketcap_ratio():
    """Calculate AI companies market cap / US GDP"""
    
    tickers = {
        "NVDA": "Nvidia",
        "MSFT": "Microsoft", 
        "GOOGL": "Google",
        # Add others as needed
    }
    
    total_marketcap = 0
    
    for ticker, name in tickers.items():
        stock = yf.Ticker(ticker)
        info = stock.info
        marketcap = info.get('marketCap', 0)
        total_marketcap += marketcap
        print(f"{name}: ${marketcap/1e9:.1f}B")
    
    # Add private companies (manual estimates)
    anthropic_valuation = 350e9  # $350B
    openai_valuation = 300e9     # ~$300B
    
    total_marketcap += anthropic_valuation + openai_valuation
    
    # US GDP (approximate, update from official sources)
    us_gdp = 28e12  # $28 trillion
    
    ratio = (total_marketcap / us_gdp) * 100
    
    tracker.add_datapoint(
        "ai_marketcap_gdp_ratio",
        datetime.now().strftime("%Y-%m-%d"),
        ratio,
        notes=f"Total AI market cap: ${total_marketcap/1e12:.2f}T"
    )
    
    return ratio
'''

# CSV import for bulk historical data
CSV_IMPORT_CODE = '''
import csv
from datetime import datetime

def import_from_csv(filepath, metric_id, date_col="date", value_col="value"):
    """Import historical data from CSV"""
    
    with open(filepath, 'r') as f:
        reader = csv.DictReader(f)
        
        for row in reader:
            tracker.add_datapoint(
                metric_id,
                row[date_col],
                float(row[value_col]),
                notes="Historical import"
            )
    
    print(f"Imported data for {metric_id} from {filepath}")

# Example usage:
# import_from_csv("lfpr_data.csv", "prime_age_lfpr")
'''


def print_manual_entry_template():
    """Print template for manual data entry"""
    print("""
MANUAL DATA ENTRY TEMPLATE
==========================

from ai_economic_dashboard import MetricTracker
tracker = MetricTracker()

# Example entries (update with real data):

# Capability metrics
tracker.add_datapoint("swe_bench", "2025-02-14", 72.5, "Claude 3.7 Sonnet")
tracker.add_datapoint("gpqa_diamond", "2025-02-14", 68.0, "Claude 3.7 Sonnet")
tracker.add_datapoint("frontiermath", "2025-02-14", 15.0, "o1 model")
tracker.add_datapoint("inference_cost", "2025-02-14", 3.0, "Claude Sonnet per 1M tokens")

# Labor metrics (from BLS)
tracker.add_datapoint("software_dev_employment", "2025-01-01", 1620, "BLS OEWS")
tracker.add_datapoint("prime_age_lfpr", "2025-01-01", 83.5, "FRED")
tracker.add_datapoint("tech_avg_hours", "2025-01-01", 40.2, "BLS CES")

# Robotics (from company reports)
tracker.add_datapoint("waymo_disengagements", "2024-12-31", 700000, "CA DMV report")
tracker.add_datapoint("industrial_robot_installs", "2024-12-31", 517, "IFR annual report")

# Geopolitical (from news/reports)
tracker.add_datapoint("chip_exports_china", "2024-12-31", 2.5, "SEMI quarterly")
tracker.add_datapoint("taiwan_incidents", "2025-02-14", 45, "Taiwan MoD 90-day MA")

# Capital/Resources
tracker.add_datapoint("ai_marketcap_gdp_ratio", "2025-02-14", 31.0, "Calculated")
tracker.add_datapoint("datacenter_electricity_price", "2025-01-01", 5.2, "EIA")

# Generate report
report = tracker.generate_report()
filepath = tracker.export_report(format="text")
print(f"Report saved to: {filepath}")
""")


def create_historical_seed_data():
    """Create seed data with reasonable estimates for demonstration"""
    return """
# Historical seed data (2024-2025)
# These are estimates/examples - replace with real data

SEED_DATA = {
    "swe_bench": [
        ("2024-03-01", 49.0, "Claude 3 Opus launch"),
        ("2024-06-01", 64.0, "Claude 3.5 Sonnet"),
        ("2024-10-01", 49.0, "Claude 3.5 Sonnet updated"),
        ("2025-01-01", 72.5, "Claude 3.7 Sonnet estimated"),
    ],
    "gpqa_diamond": [
        ("2024-03-01", 50.4, "Claude 3 Opus"),
        ("2024-06-01", 59.4, "Claude 3.5 Sonnet"),
        ("2025-01-01", 68.0, "Estimated current"),
    ],
    "frontiermath": [
        ("2024-09-01", 2.0, "GPT-4"),
        ("2024-12-01", 15.0, "o1"),
        ("2025-01-01", 17.0, "Estimated current"),
    ],
    "inference_cost": [
        ("2024-03-01", 15.0, "Claude 3 Opus"),
        ("2024-06-01", 3.0, "Claude 3.5 Sonnet"),
        ("2025-01-01", 3.0, "Current Sonnet"),
    ],
    "prime_age_lfpr": [
        ("2024-01-01", 83.4),
        ("2024-04-01", 83.5),
        ("2024-07-01", 83.6),
        ("2024-10-01", 83.5),
        ("2025-01-01", 83.5),
    ],
    "software_dev_employment": [
        ("2024-01-01", 1610),
        ("2024-04-01", 1615),
        ("2024-07-01", 1620),
        ("2024-10-01", 1625),
        ("2025-01-01", 1620),
    ],
    "ai_marketcap_gdp_ratio": [
        ("2024-01-01", 25.0),
        ("2024-04-01", 28.0),
        ("2024-07-01", 29.0),
        ("2024-10-01", 30.0),
        ("2025-01-01", 31.0),
    ],
    "taiwan_incidents": [
        ("2024-01-01", 35),
        ("2024-04-01", 38),
        ("2024-07-01", 42),
        ("2024-10-01", 40),
        ("2025-01-01", 45),
    ],
}

# Load into tracker
from ai_economic_dashboard import MetricTracker
tracker = MetricTracker()

for metric_id, datapoints in SEED_DATA.items():
    for dp in datapoints:
        if len(dp) == 3:
            date, value, notes = dp
        else:
            date, value = dp
            notes = "Historical data"
        
        tracker.add_datapoint(metric_id, date, value, notes)

print("Seed data loaded successfully")
"""


if __name__ == "__main__":
    print(FETCH_INSTRUCTIONS)
    print("\n" + "="*60 + "\n")
    print_manual_entry_template()
    print("\n" + "="*60 + "\n")
    print("SEED DATA GENERATOR")
    print(create_historical_seed_data())
