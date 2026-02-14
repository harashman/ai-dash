# AI/Economic Tracking Dashboard

A comprehensive monitoring system for tracking AI development and its economic impact.

## Overview

This dashboard tracks 15 key metrics across 6 categories:
- **Capability**: AI model performance (SWE-bench, GPQA, FrontierMath, costs, compute)
- **Labor**: Employment, participation rates, working hours
- **Robotics**: Autonomous vehicles, industrial deployment
- **Geopolitical**: Chip exports, Taiwan tensions
- **Capital**: Market concentration, inequality
- **Resources**: Energy costs

## Quick Start

### 1. Initial Setup
```bash
python3 setup_dashboard.py
```

This initializes the dashboard with historical seed data (2024-2025).

### 2. View Reports

**Text Report:**
```bash
cat dashboard_data/report_*.txt
```

**JSON Report:**
```bash
cat dashboard_data/report_*.json
```

**Visual Dashboard:**
Open `dashboard.html` in a web browser

### 3. Add New Data

```python
from ai_economic_dashboard import MetricTracker

tracker = MetricTracker()

# Add a new datapoint
tracker.add_datapoint(
    metric_id="swe_bench",
    date="2025-02-15",
    value=75.0,
    notes="Claude 4.0 Sonnet release"
)

# Generate updated report
tracker.export_report(format="text")
```

## Available Metrics

### Capability Metrics
| Metric ID | Description | Source | Update Frequency |
|-----------|-------------|--------|------------------|
| `swe_bench` | SWE-bench Verified score (%) | swebench.com | Model releases |
| `gpqa_diamond` | PhD-level reasoning (%) | Model cards | Model releases |
| `frontiermath` | Novel math problems (%) | epoch.ai | Quarterly |
| `inference_cost` | Cost per 1M tokens ($) | Company pricing | Monthly |
| `training_compute` | Training FLOPs (log10) | epoch.ai | Model releases |

### Labor Metrics
| Metric ID | Description | Source | Update Frequency |
|-----------|-------------|--------|------------------|
| `software_dev_employment` | Employed developers (thousands) | BLS OEWS | Monthly |
| `prime_age_lfpr` | Labor participation 25-54 (%) | FRED | Monthly |
| `tech_avg_hours` | Tech sector hours/week | BLS CES | Monthly |

### Robotics Metrics
| Metric ID | Description | Source | Update Frequency |
|-----------|-------------|--------|------------------|
| `waymo_disengagements` | Miles per disengagement | CA DMV | Quarterly |
| `industrial_robot_installs` | Annual installations (thousands) | IFR | Annual |

### Geopolitical Metrics
| Metric ID | Description | Source | Update Frequency |
|-----------|-------------|--------|------------------|
| `chip_exports_china` | Chipmaking equipment exports ($B) | SEMI | Quarterly |
| `taiwan_incidents` | Military incidents 90-day MA | Taiwan MoD | Daily |

### Capital Metrics
| Metric ID | Description | Source | Update Frequency |
|-----------|-------------|--------|------------------|
| `ai_marketcap_gdp_ratio` | AI companies / US GDP (%) | Calculated | Monthly |
| `gini_coefficient` | Income inequality | Census | Annual |

### Resource Metrics
| Metric ID | Description | Source | Update Frequency |
|-----------|-------------|--------|------------------|
| `datacenter_electricity_price` | Industrial electricity (¢/kWh) | EIA | Monthly |

## Data Sources & Collection

### Automated Collection (When Network Available)

See `data_fetchers.py` for scripts to automate data collection from:
- **FRED API**: Labor market data (requires free API key)
- **BLS API**: Employment statistics
- **Yahoo Finance**: Market capitalizations

### Manual Collection

For metrics without APIs:
1. **Model Benchmarks**: Check company announcements and leaderboards
2. **Geopolitical**: Track Taiwan MoD reports, SEMI quarterly reports
3. **Market Data**: Update private company valuations from funding announcements

### Example Data Sources

**SWE-bench**: https://www.swebench.com
**FRED**: https://fred.stlouisfed.org (Series: LNS11300060)
**BLS**: https://www.bls.gov/oes/
**Epoch AI**: https://epochai.org
**Taiwan MoD**: https://www.mnd.gov.tw
**IFR**: https://ifr.org
**CA DMV**: https://www.dmv.ca.gov/portal/vehicle-industry-services/autonomous-vehicles/

## Thresholds & Alerts

Each metric has warning and critical thresholds:

**Capability Metrics (higher = more capable)**
- SWE-bench >90% = Junior dev replacement
- GPQA >85% = PhD-level reasoning
- FrontierMath >50% = Mathematician-level

**Labor Metrics (lower = concerning)**
- LFPR <81% = Warning, <80% = Critical
- Software employment: -10% = Warning, -20% = Critical

**Geopolitical (context-dependent)**
- Taiwan incidents >80/day = Warning, >100/day = Critical
- Chip exports <$2B = Warning, <$0.5B = Critical

## File Structure

```
.
├── ai_economic_dashboard.py   # Core tracking system
├── setup_dashboard.py          # Setup with seed data
├── data_fetchers.py            # Data collection scripts
├── dashboard.html              # Visual dashboard
├── dashboard_data/             # Data storage
│   ├── *.json                  # Metric data files
│   ├── report_*.json           # JSON reports
│   ├── report_*.txt            # Text reports
│   └── dashboard_current.json  # Current state for HTML
└── README.md                   # This file
```

## Advanced Usage

### Calculate Trends
```python
trend = tracker.calculate_trend("swe_bench", periods=3)
print(trend)
# {
#   'trend': 'increasing',
#   'slope': 7.25,
#   'percent_change': 47.96,
#   'periods': 3,
#   'latest_value': 72.5
# }
```

### Check Thresholds
```python
status = tracker.check_thresholds("swe_bench")
print(status)
# {
#   'status': 'warning_good',
#   'date': '2025-01-15',
#   'value': 72.5,
#   'threshold_crossed': 'warning'
# }
```

### Generate Full Report
```python
report = tracker.generate_report()

# Access summary
print(f"Critical alerts: {report['summary']['critical_alerts']}")

# Access by category
for metric in report['categories']['capability']:
    print(f"{metric['name']}: {metric['status']['value']}")
```

### Import Historical Data from CSV
```python
import csv

with open('historical_data.csv', 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        tracker.add_datapoint(
            row['metric_id'],
            row['date'],
            float(row['value']),
            row.get('notes', '')
        )
```

## Updating the Dashboard

### Daily Updates
Track fast-moving metrics:
```python
# Taiwan incidents (daily)
tracker.add_datapoint("taiwan_incidents", "2025-02-15", 46)
```

### Weekly Updates
Track market data:
```python
# Calculate AI market cap ratio
# NVDA + MSFT + GOOGL + Anthropic + OpenAI valuations
tracker.add_datapoint("ai_marketcap_gdp_ratio", "2025-02-15", 32.5)
```

### Monthly Updates
Track labor, energy:
```python
# From FRED/BLS
tracker.add_datapoint("prime_age_lfpr", "2025-02-01", 83.4)
tracker.add_datapoint("datacenter_electricity_price", "2025-02-01", 5.6)
```

### On Model Releases
Track capability immediately:
```python
tracker.add_datapoint("swe_bench", "2025-02-20", 78.0, "Claude 4.0 Opus")
tracker.add_datapoint("gpqa_diamond", "2025-02-20", 72.0, "Claude 4.0 Opus")
```

## Interpreting the Dashboard

### What to Watch For

**Breakthrough Indicators:**
- SWE-bench >85% (approaching human expert)
- FrontierMath >30% (genuine reasoning)
- Training compute >26 (10x increase)

**Labor Market Stress:**
- Software employment declining for 2+ quarters
- LFPR dropping below 82%
- Tech hours falling below 38/week

**Deployment Acceleration:**
- Waymo >1M miles per disengagement
- Robot installations >40% YoY growth

**Geopolitical Escalation:**
- Taiwan incidents doubling baseline
- Chip exports approaching zero
- Both together = high risk

**Capital Concentration:**
- AI/GDP ratio >40% (vortex confirmed)
- Gini >0.52 (extreme inequality)

### Scenario Detection

Monitor combinations:
- **Managed Dystopia**: High capability + stable labor (via UBI)
- **Chaotic Collapse**: High capability + labor crash + no safety net
- **Plateau**: Stalled capability metrics
- **Hot War**: Taiwan incidents spike + chip export collapse

## Limitations & Notes

1. **Data Lag**: Some metrics (BLS, Census) have 1-3 month delays
2. **Estimates**: Recent data often estimated, update when official
3. **Private Companies**: Anthropic/OpenAI valuations are estimates
4. **Thresholds**: Set based on analysis, may need adjustment
5. **Network**: Automated fetching requires network access (currently disabled)

## Future Enhancements

- [ ] Automated FRED/BLS fetching
- [ ] Web scraping for benchmark leaderboards
- [ ] Alert notifications (email/Slack)
- [ ] Correlation analysis between metrics
- [ ] Scenario probability calculator
- [ ] Export to spreadsheet
- [ ] Mobile-friendly dashboard
- [ ] Historical backfill scripts

## Contributing Data

To contribute updated data:
1. Fork/clone repository
2. Add datapoints with citations
3. Regenerate reports
4. Submit with sources documented

## License

This is a personal tracking tool. Data sources have their own licenses.
Consult original sources for redistribution rights.

## Contact

For questions about methodology or data sources, see source links above.
