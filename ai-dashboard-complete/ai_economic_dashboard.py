#!/usr/bin/env python3
"""
AI/Economic Tracking Dashboard
Monitors key metrics for AI development and economic impact
"""

import json
import datetime
from typing import Dict, List, Any
from pathlib import Path

class MetricTracker:
    """Core class for tracking and analyzing metrics"""
    
    def __init__(self, data_dir: str = "./dashboard_data"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)
        
        # Define all metrics we're tracking
        self.metrics_config = {
            # CAPABILITY METRICS
            "swe_bench": {
                "name": "SWE-bench Verified Score",
                "category": "capability",
                "unit": "percentage",
                "source": "swebench.com",
                "update_frequency": "model_release",
                "threshold_warning": 90,
                "threshold_critical": 95,
                "description": "Ability to solve real GitHub issues"
            },
            "gpqa_diamond": {
                "name": "GPQA Diamond (PhD-level)",
                "category": "capability", 
                "unit": "percentage",
                "source": "model_cards",
                "update_frequency": "model_release",
                "threshold_warning": 80,
                "threshold_critical": 90,
                "description": "Graduate-level science reasoning"
            },
            "frontiermath": {
                "name": "FrontierMath Score",
                "category": "capability",
                "unit": "percentage", 
                "source": "epoch.ai",
                "update_frequency": "quarterly",
                "threshold_warning": 30,
                "threshold_critical": 50,
                "description": "Novel mathematics problems"
            },
            "inference_cost": {
                "name": "Inference Cost per 1M tokens",
                "category": "capability",
                "unit": "USD",
                "source": "company_pricing",
                "update_frequency": "monthly",
                "threshold_warning": None,
                "threshold_critical": None,
                "description": "Cost efficiency trend",
                "direction": "lower_better"
            },
            "training_compute": {
                "name": "Training Compute (FLOPs)",
                "category": "capability",
                "unit": "log10_flops",
                "source": "epoch.ai",
                "update_frequency": "model_release",
                "threshold_warning": None,
                "threshold_critical": None,
                "description": "Compute used to train frontier models"
            },
            
            # LABOR MARKET METRICS
            "software_dev_employment": {
                "name": "Software Developer Employment",
                "category": "labor",
                "unit": "thousands",
                "source": "BLS",
                "series_id": "OEUS000000015125200000003",
                "update_frequency": "monthly",
                "baseline": 1600,
                "threshold_warning": -10,  # % change
                "threshold_critical": -20,
                "description": "Number of employed software developers"
            },
            "prime_age_lfpr": {
                "name": "Labor Force Participation (25-54)",
                "category": "labor",
                "unit": "percentage",
                "source": "FRED",
                "series_id": "LNS11300060",
                "update_frequency": "monthly",
                "baseline": 83.5,
                "threshold_warning": 81.0,
                "threshold_critical": 80.0,
                "description": "Prime-age labor force participation"
            },
            "tech_avg_hours": {
                "name": "Tech Sector Avg Weekly Hours",
                "category": "labor",
                "unit": "hours",
                "source": "BLS",
                "series_id": "CES6054000002",
                "update_frequency": "monthly",
                "baseline": 40,
                "threshold_warning": 35,
                "threshold_critical": 32,
                "description": "Average hours worked in tech"
            },
            
            # ROBOTICS METRICS
            "waymo_disengagements": {
                "name": "Waymo Miles per Disengagement",
                "category": "robotics",
                "unit": "miles",
                "source": "CA_DMV",
                "update_frequency": "quarterly",
                "threshold_warning": 500000,
                "threshold_critical": 1000000,
                "description": "Autonomous vehicle reliability"
            },
            "industrial_robot_installs": {
                "name": "Industrial Robot Installations",
                "category": "robotics",
                "unit": "thousands_per_year",
                "source": "IFR",
                "update_frequency": "annual",
                "baseline": 517,
                "threshold_warning": None,
                "threshold_critical": None,
                "description": "Annual robot deployments globally"
            },
            
            # GEOPOLITICAL METRICS
            "chip_exports_china": {
                "name": "Semiconductor Equipment Exports to China",
                "category": "geopolitical",
                "unit": "billions_USD",
                "source": "SEMI",
                "update_frequency": "quarterly",
                "baseline": 5.0,
                "threshold_warning": 2.0,
                "threshold_critical": 0.5,
                "description": "Chipmaking equipment exports",
                "direction": "lower_worse"
            },
            "taiwan_incidents": {
                "name": "Taiwan Strait Incidents (90-day MA)",
                "category": "geopolitical",
                "unit": "incidents_per_day",
                "source": "Taiwan_MoD",
                "update_frequency": "daily",
                "baseline": 40,
                "threshold_warning": 80,
                "threshold_critical": 100,
                "description": "Chinese military activity near Taiwan"
            },
            
            # CAPITAL CONCENTRATION METRICS
            "ai_marketcap_gdp_ratio": {
                "name": "AI Companies Market Cap / US GDP",
                "category": "capital",
                "unit": "percentage",
                "source": "calculated",
                "update_frequency": "monthly",
                "baseline": 31,
                "threshold_warning": 40,
                "threshold_critical": 50,
                "description": "AI company valuations vs economy"
            },
            "gini_coefficient": {
                "name": "US Gini Coefficient",
                "category": "capital",
                "unit": "coefficient",
                "source": "Census",
                "update_frequency": "annual",
                "baseline": 0.49,
                "threshold_warning": 0.52,
                "threshold_critical": 0.55,
                "description": "Income inequality measure"
            },
            
            # RESOURCE METRICS
            "datacenter_electricity_price": {
                "name": "Data Center Electricity Price",
                "category": "resources",
                "unit": "cents_per_kwh",
                "source": "EIA",
                "update_frequency": "monthly",
                "baseline": 5.0,
                "threshold_warning": 7.0,
                "threshold_critical": 10.0,
                "description": "Industrial electricity rates"
            }
        }
    
    def add_datapoint(self, metric_id: str, date: str, value: float, notes: str = ""):
        """Add a new datapoint for a metric"""
        filepath = self.data_dir / f"{metric_id}.json"
        
        # Load existing data or create new
        if filepath.exists():
            with open(filepath, 'r') as f:
                data = json.load(f)
        else:
            data = {
                "metric_id": metric_id,
                "config": self.metrics_config.get(metric_id, {}),
                "datapoints": []
            }
        
        # Add new datapoint
        data["datapoints"].append({
            "date": date,
            "value": value,
            "notes": notes,
            "recorded_at": datetime.datetime.now().isoformat()
        })
        
        # Sort by date
        data["datapoints"].sort(key=lambda x: x["date"])
        
        # Save
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"Added datapoint for {metric_id}: {value} on {date}")
    
    def get_metric_data(self, metric_id: str) -> Dict:
        """Retrieve all data for a metric"""
        filepath = self.data_dir / f"{metric_id}.json"
        if filepath.exists():
            with open(filepath, 'r') as f:
                return json.load(f)
        return None
    
    def get_latest_value(self, metric_id: str) -> tuple:
        """Get the most recent value for a metric"""
        data = self.get_metric_data(metric_id)
        if data and data["datapoints"]:
            latest = data["datapoints"][-1]
            return latest["date"], latest["value"]
        return None, None
    
    def check_thresholds(self, metric_id: str) -> Dict:
        """Check if metric has crossed warning/critical thresholds"""
        config = self.metrics_config.get(metric_id)
        if not config:
            return {"status": "unknown"}
        
        date, value = self.get_latest_value(metric_id)
        if value is None:
            return {"status": "no_data"}
        
        status = {
            "status": "normal",
            "date": date,
            "value": value,
            "threshold_crossed": None
        }
        
        # Check thresholds based on direction
        direction = config.get("direction", "higher_better")
        warning = config.get("threshold_warning")
        critical = config.get("threshold_critical")
        
        if direction == "higher_better":
            if critical and value >= critical:
                status["status"] = "critical_good"
                status["threshold_crossed"] = "critical"
            elif warning and value >= warning:
                status["status"] = "warning_good"
                status["threshold_crossed"] = "warning"
        elif direction == "lower_better":
            if critical and value <= critical:
                status["status"] = "critical_good"
                status["threshold_crossed"] = "critical"
            elif warning and value <= warning:
                status["status"] = "warning_good"
                status["threshold_crossed"] = "warning"
        else:  # lower_worse (e.g., labor metrics)
            if critical and value <= critical:
                status["status"] = "critical_bad"
                status["threshold_crossed"] = "critical"
            elif warning and value <= warning:
                status["status"] = "warning_bad"
                status["threshold_crossed"] = "warning"
        
        return status
    
    def calculate_trend(self, metric_id: str, periods: int = 3) -> Dict:
        """Calculate trend over recent periods"""
        data = self.get_metric_data(metric_id)
        if not data or len(data["datapoints"]) < 2:
            return {"trend": "insufficient_data"}
        
        recent = data["datapoints"][-periods:]
        if len(recent) < 2:
            return {"trend": "insufficient_data"}
        
        values = [dp["value"] for dp in recent]
        
        # Simple linear trend
        n = len(values)
        x = list(range(n))
        x_mean = sum(x) / n
        y_mean = sum(values) / n
        
        numerator = sum((x[i] - x_mean) * (values[i] - y_mean) for i in range(n))
        denominator = sum((x[i] - x_mean) ** 2 for i in range(n))
        
        if denominator == 0:
            slope = 0
        else:
            slope = numerator / denominator
        
        # Percentage change
        pct_change = ((values[-1] - values[0]) / values[0] * 100) if values[0] != 0 else 0
        
        return {
            "trend": "increasing" if slope > 0 else "decreasing" if slope < 0 else "flat",
            "slope": slope,
            "percent_change": pct_change,
            "periods": len(values),
            "latest_value": values[-1],
            "previous_value": values[0]
        }
    
    def generate_report(self) -> Dict:
        """Generate comprehensive status report"""
        report = {
            "generated_at": datetime.datetime.now().isoformat(),
            "categories": {},
            "alerts": [],
            "summary": {}
        }
        
        # Organize by category
        for metric_id, config in self.metrics_config.items():
            category = config["category"]
            if category not in report["categories"]:
                report["categories"][category] = []
            
            status = self.check_thresholds(metric_id)
            trend = self.calculate_trend(metric_id)
            
            metric_report = {
                "id": metric_id,
                "name": config["name"],
                "status": status,
                "trend": trend,
                "description": config["description"]
            }
            
            report["categories"][category].append(metric_report)
            
            # Add to alerts if critical/warning
            if "bad" in status.get("status", ""):
                report["alerts"].append({
                    "severity": "critical" if "critical" in status["status"] else "warning",
                    "metric": config["name"],
                    "value": status["value"],
                    "threshold": status.get("threshold_crossed"),
                    "category": category
                })
        
        # Generate summary
        report["summary"] = {
            "total_metrics": len(self.metrics_config),
            "critical_alerts": sum(1 for a in report["alerts"] if a["severity"] == "critical"),
            "warning_alerts": sum(1 for a in report["alerts"] if a["severity"] == "warning"),
            "categories_tracked": len(report["categories"])
        }
        
        return report
    
    def export_report(self, format: str = "json") -> str:
        """Export report to file"""
        report = self.generate_report()
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if format == "json":
            filepath = self.data_dir / f"report_{timestamp}.json"
            with open(filepath, 'w') as f:
                json.dump(report, f, indent=2)
        elif format == "text":
            filepath = self.data_dir / f"report_{timestamp}.txt"
            with open(filepath, 'w') as f:
                f.write("=== AI/ECONOMIC TRACKING DASHBOARD ===\n")
                f.write(f"Generated: {report['generated_at']}\n\n")
                
                # Summary
                f.write("SUMMARY\n")
                f.write(f"  Total Metrics: {report['summary']['total_metrics']}\n")
                f.write(f"  Critical Alerts: {report['summary']['critical_alerts']}\n")
                f.write(f"  Warning Alerts: {report['summary']['warning_alerts']}\n\n")
                
                # Alerts
                if report['alerts']:
                    f.write("ALERTS\n")
                    for alert in report['alerts']:
                        f.write(f"  [{alert['severity'].upper()}] {alert['metric']}: {alert['value']}\n")
                    f.write("\n")
                
                # By Category
                for category, metrics in report['categories'].items():
                    f.write(f"{category.upper()}\n")
                    for metric in metrics:
                        f.write(f"  {metric['name']}:\n")
                        if metric['status']['value'] is not None:
                            f.write(f"    Current: {metric['status']['value']}\n")
                            f.write(f"    Trend: {metric['trend'].get('trend', 'N/A')}\n")
                        else:
                            f.write(f"    Status: No data\n")
                    f.write("\n")
        
        return str(filepath)


def main():
    """Demo usage"""
    tracker = MetricTracker()
    
    print("AI/Economic Tracking Dashboard initialized")
    print(f"Tracking {len(tracker.metrics_config)} metrics across categories:")
    
    categories = {}
    for config in tracker.metrics_config.values():
        cat = config['category']
        categories[cat] = categories.get(cat, 0) + 1
    
    for cat, count in categories.items():
        print(f"  - {cat}: {count} metrics")
    
    print("\nGenerate a report with: tracker.generate_report()")
    print("Add data with: tracker.add_datapoint('metric_id', 'YYYY-MM-DD', value)")
    
    return tracker


if __name__ == "__main__":
    tracker = main()
