"""
Manual metrics endpoint - returns cached/manually updated values
Update this file when you have new data
"""

from http.server import BaseHTTPRequestHandler
import json
from datetime import datetime

# MANUALLY UPDATE THESE VALUES
# Check sources weekly/monthly and update here
MANUAL_METRICS = {
    "last_updated": "2025-02-14",
    "updated_by": "manual",
    
    # CAPABILITY METRICS (Update on model releases)
    "capability": {
        "swe_bench": {
            "value": 72.5,
            "date": "2025-01-15",
            "source": "Claude 3.7 Sonnet",
            "url": "https://www.swebench.com",
            "threshold_warning": 90,
            "threshold_critical": 95
        },
        "gpqa_diamond": {
            "value": 68.0,
            "date": "2025-01-15",
            "source": "Claude 3.7 Sonnet",
            "threshold_warning": 80,
            "threshold_critical": 90
        },
        "frontiermath": {
            "value": 17.0,
            "date": "2025-01-15",
            "source": "o1 model",
            "url": "https://epoch.ai/frontiermath",
            "threshold_warning": 30,
            "threshold_critical": 50
        },
        "inference_cost": {
            "value": 3.0,
            "date": "2025-01-15",
            "unit": "USD_per_1M_tokens",
            "source": "Claude Sonnet pricing",
            "url": "https://www.anthropic.com/pricing"
        }
    },
    
    # LABOR METRICS (Update monthly from FRED/BLS)
    "labor": {
        "prime_age_lfpr": {
            "value": 83.5,
            "date": "2025-01-01",
            "source": "FRED",
            "series_id": "LNS11300060",
            "url": "https://fred.stlouisfed.org/series/LNS11300060",
            "baseline": 83.5,
            "threshold_warning": 81.0,
            "threshold_critical": 80.0
        },
        "software_dev_employment": {
            "value": 1620,
            "date": "2025-01-01",
            "unit": "thousands",
            "source": "BLS OEWS estimate",
            "url": "https://www.bls.gov/oes/",
            "baseline": 1600,
            "change_warning": -10,  # % change
            "change_critical": -20
        },
        "tech_avg_hours": {
            "value": 40.0,
            "date": "2025-01-01",
            "source": "BLS CES estimate",
            "baseline": 40,
            "threshold_warning": 35,
            "threshold_critical": 32
        }
    },
    
    # ROBOTICS (Update quarterly/annually)
    "robotics": {
        "waymo_disengagements": {
            "value": 800000,
            "date": "2024-12-31",
            "unit": "miles_per_disengagement",
            "source": "CA DMV 2024 estimate",
            "url": "https://www.dmv.ca.gov/portal/vehicle-industry-services/autonomous-vehicles/",
            "threshold_warning": 500000,
            "threshold_critical": 1000000
        },
        "industrial_robot_installs": {
            "value": 590,
            "date": "2024-12-31",
            "unit": "thousands_per_year",
            "source": "IFR 2024 estimate",
            "url": "https://ifr.org",
            "baseline": 517
        }
    },
    
    # GEOPOLITICAL (Update weekly for Taiwan, quarterly for chips)
    "geopolitical": {
        "taiwan_incidents": {
            "value": 45,
            "date": "2025-02-14",
            "unit": "incidents_per_day_90day_MA",
            "source": "Taiwan MoD",
            "url": "https://www.mnd.gov.tw",
            "baseline": 40,
            "threshold_warning": 80,
            "threshold_critical": 100
        },
        "chip_exports_china": {
            "value": 2.0,
            "date": "2025-01-01",
            "unit": "billions_USD_per_quarter",
            "source": "SEMI Q1 2025 estimate",
            "baseline": 5.0,
            "threshold_warning": 2.0,
            "threshold_critical": 0.5
        }
    },
    
    # CAPITAL (Update monthly for ratio, annually for Gini)
    "capital": {
        "ai_marketcap_gdp_ratio": {
            "value": 31.0,
            "date": "2025-02-14",
            "unit": "percentage",
            "source": "Calculated",
            "components": {
                "nvda": 2900,
                "msft": 3100,
                "googl": 2000,
                "anthropic": 350,
                "openai": 300,
                "total_billions": 8650,
                "us_gdp_billions": 28000
            },
            "baseline": 31,
            "threshold_warning": 40,
            "threshold_critical": 50
        },
        "gini_coefficient": {
            "value": 0.494,
            "date": "2024-12-31",
            "source": "Census estimate",
            "url": "https://www.census.gov/topics/income-poverty/income-inequality.html",
            "baseline": 0.49,
            "threshold_warning": 0.52,
            "threshold_critical": 0.55
        }
    },
    
    # RESOURCES (Update monthly)
    "resources": {
        "datacenter_electricity": {
            "value": 5.5,
            "date": "2025-01-01",
            "unit": "cents_per_kwh",
            "source": "EIA estimate",
            "url": "https://www.eia.gov/electricity/monthly/",
            "baseline": 5.0,
            "threshold_warning": 7.0,
            "threshold_critical": 10.0
        }
    }
}


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        """Return manually updated metrics"""
        
        # Calculate status for each metric
        response = {
            "timestamp": datetime.now().isoformat(),
            "last_manual_update": MANUAL_METRICS["last_updated"],
            "status": "success",
            "metrics": MANUAL_METRICS,
            "alerts": []
        }
        
        # Check thresholds and generate alerts
        for category, metrics in MANUAL_METRICS.items():
            if category in ["last_updated", "updated_by"]:
                continue
                
            for metric_id, metric_data in metrics.items():
                if not isinstance(metric_data, dict):
                    continue
                    
                value = metric_data.get("value")
                if value is None:
                    continue
                
                # Check thresholds
                warning = metric_data.get("threshold_warning")
                critical = metric_data.get("threshold_critical")
                
                if critical and value >= critical:
                    response["alerts"].append({
                        "severity": "critical",
                        "metric": metric_id,
                        "category": category,
                        "value": value,
                        "threshold": critical,
                        "message": f"{metric_id} has reached critical threshold"
                    })
                elif warning and value >= warning:
                    response["alerts"].append({
                        "severity": "warning",
                        "metric": metric_id,
                        "category": category,
                        "value": value,
                        "threshold": warning,
                        "message": f"{metric_id} approaching critical levels"
                    })
        
        # Send response
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'public, max-age=300')  # Cache 5 minutes
        self.end_headers()
        self.wfile.write(json.dumps(response, indent=2).encode())
    
    def do_OPTIONS(self):
        """Handle CORS preflight"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
