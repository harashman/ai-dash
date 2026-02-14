# AI/Economic Tracking Dashboard - Quick Start Guide

## What You Have

A complete monitoring system for tracking AI development and economic impact with:
- **15 metrics** across 6 categories (capability, labor, robotics, geopolitical, capital, resources)
- **Historical data** (2024-2025) already loaded
- **Automated reporting** in JSON and text formats
- **Visual dashboard** (HTML with charts)
- **Extensible system** for adding new data

## Immediate Actions

### 1. View Current State

**Text Report** (easiest):
```bash
cat dashboard_data/report_*.txt
```

Shows current values and trends for all metrics.

**Visual Dashboard**:
Open `dashboard.html` in any web browser to see charts.

### 2. Update with Latest Data

When you find new data (model releases, economic reports):

```python
from ai_economic_dashboard import MetricTracker

tracker = MetricTracker()

# Example: New model release
tracker.add_datapoint("swe_bench", "2025-02-15", 75.0, "Claude 4.0")

# Regenerate reports
tracker.export_report(format="text")
```

### 3. Weekly Monitoring Routine

**Every Monday** (5 minutes):
1. Check for model releases (Anthropic, OpenAI blogs)
2. Check Taiwan MoD for incident counts
3. Update any changed metrics
4. Review alerts in generated report

**Monthly** (15 minutes):
1. FRED data: https://fred.stlouisfed.org/series/LNS11300060
2. BLS employment: https://www.bls.gov/oes/
3. Market caps: Calculate AI company valuations
4. Energy costs: https://www.eia.gov/

## Key Metrics to Watch

### Critical Thresholds

**SWE-bench >90%** → Junior developers replaceable
**LFPR <80%** → Labor market crisis
**Taiwan incidents >100/day** → War risk high
**AI/GDP ratio >50%** → Economic vortex confirmed

### Leading Indicators

**FrontierMath score** → True reasoning capability
**Waymo disengagements** → Physical automation readiness
**Chip exports to China** → Geopolitical decoupling
**Inference costs** → Economic viability

## Data Sources (Bookmark These)

### Check Weekly
- **SWE-bench**: https://www.swebench.com
- **Anthropic blog**: https://www.anthropic.com/news
- **Taiwan MoD**: https://www.mnd.gov.tw

### Check Monthly
- **FRED** (Labor): https://fred.stlouisfed.org/series/LNS11300060
- **BLS** (Employment): https://www.bls.gov/oes/
- **EIA** (Energy): https://www.eia.gov/electricity/monthly/

### Check Quarterly
- **Epoch AI**: https://epochai.org (compute trends)
- **IFR**: https://ifr.org (robotics)
- **SEMI**: Industry reports (chip exports)

### Check Annually
- **Census** (Gini): https://www.census.gov/topics/income-poverty/income-inequality.html

## Common Tasks

### Add Multiple Datapoints
```python
tracker = MetricTracker()

# After BLS monthly release
tracker.add_datapoint("software_dev_employment", "2025-02-01", 1615)
tracker.add_datapoint("tech_avg_hours", "2025-02-01", 39.8)
tracker.add_datapoint("prime_age_lfpr", "2025-02-01", 83.3)

# Generate updated report
report_path = tracker.export_report(format="text")
print(f"Report: {report_path}")
```

### Check Specific Metric Status
```python
tracker = MetricTracker()

# Get latest value
date, value = tracker.get_latest_value("swe_bench")
print(f"SWE-bench: {value}% as of {date}")

# Check if threshold crossed
status = tracker.check_thresholds("swe_bench")
if "bad" in status['status']:
    print(f"⚠ WARNING: {status}")
```

### View Trend
```python
tracker = MetricTracker()

trend = tracker.calculate_trend("ai_marketcap_gdp_ratio", periods=5)
print(f"AI/GDP Ratio: {trend['percent_change']:.1f}% change")
print(f"Trend: {trend['trend']}")
```

## Automation Setup (Optional)

### With Network Access

1. Get free FRED API key: https://fred.stlouisfed.org/docs/api/api_key.html

2. Create `fetch_weekly.py`:
```python
import requests
from ai_economic_dashboard import MetricTracker

FRED_API_KEY = "your_key_here"

def fetch_lfpr():
    url = f"https://api.stlouisfed.org/fred/series/observations"
    params = {
        "series_id": "LNS11300060",
        "api_key": FRED_API_KEY,
        "file_type": "json",
        "limit": 1,
        "sort_order": "desc"
    }
    r = requests.get(url, params=params)
    data = r.json()["observations"][0]
    return data["date"], float(data["value"])

tracker = MetricTracker()
date, value = fetch_lfpr()
tracker.add_datapoint("prime_age_lfpr", date, value, "FRED auto-fetch")
tracker.export_report(format="text")
```

3. Run weekly: `python3 fetch_weekly.py`

### Manual CSV Import

If you have historical data in CSV:
```python
import csv
tracker = MetricTracker()

with open('data.csv', 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        tracker.add_datapoint(
            row['metric_id'],
            row['date'],
            float(row['value']),
            row['notes']
        )
```

## Interpreting Results

### Scenario Detection

**Look for these patterns:**

**Managed Dystopia (Dario's vision)**:
- ✓ Capability metrics rising fast
- ✓ Labor metrics stable (UBI implemented)
- ✓ Capital concentration high
- ✓ Geopolitical cold war
→ Caste system with safety net

**Chaotic Collapse**:
- ✓ Capability metrics rising fast
- ✗ Labor metrics crashing
- ✓ No UBI (political gridlock)
- ? Geopolitical instability
→ Social breakdown

**Plateau**:
- ✗ Capability metrics stalling
- ✓ Labor metrics stable
- ✓ Slow deployment
→ Slower transformation, more time to adapt

**Hot War**:
- ✓ Taiwan incidents spiking
- ✓ Chip exports near zero
- ✓ Military escalation
→ Everything else becomes irrelevant

### Key Correlations to Watch

1. **Capability + Labor**: Do job losses follow capability gains? (6-12 month lag expected)

2. **Robotics + Manufacturing**: Are robot installations accelerating? (Indicates physical automation wave)

3. **Chip Exports + Taiwan Tensions**: Both declining = decoupling accelerating

4. **AI Market Cap + GDP**: Ratio >40% confirms "vortex" thesis

## Troubleshooting

**"No such file or directory"**
→ Run `python3 setup_dashboard.py` first

**"Module not found"**
→ Make sure you're in the dashboard directory

**"No data for metric"**
→ Check `dashboard_data/*.json` files exist

**Charts not showing in HTML**
→ Make sure `dashboard_current.json` exists
→ Open HTML from file:// not HTTP

## Next Steps

1. **Bookmark data sources** (see list above)
2. **Set calendar reminders** for weekly/monthly updates
3. **Export current report** and save for comparison
4. **Track 3-5 key metrics** most relevant to your thesis
5. **Share** dashboard with others tracking these trends

## Files Reference

```
README.md                      ← Full documentation
QUICK_START.md                 ← This file
ai_economic_dashboard.py       ← Core system
setup_dashboard.py             ← Initial setup
data_fetchers.py               ← Automation helpers
dashboard.html                 ← Visual interface
dashboard_data/
  ├── *.json                   ← Individual metrics
  ├── report_*.txt             ← Generated reports
  └── dashboard_current.json   ← Current state
```

## Support

For methodology questions, see README.md
For data sources, see links in this guide
For technical issues, check the Python files have detailed comments

---

**Remember**: This is a tool for **systematic tracking**, not speculation.
Update regularly, watch for threshold crossings, detect scenario patterns.

The goal is to **position correctly** as the future unfolds, whatever it may be.
