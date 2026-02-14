#!/usr/bin/env python3
"""
Setup script - initializes dashboard with seed data
Run this first to populate the dashboard with example data
"""

from ai_economic_dashboard import MetricTracker
from datetime import datetime, timedelta
import json

def setup_dashboard_with_seed_data():
    """Initialize dashboard with historical seed data"""
    
    print("Initializing AI/Economic Tracking Dashboard...")
    tracker = MetricTracker()
    
    # CAPABILITY METRICS - Based on public announcements
    print("\n[1/6] Loading capability metrics...")
    
    # SWE-bench Verified scores
    swe_data = [
        ("2024-03-04", 49.0, "Claude 3 Opus launch"),
        ("2024-06-20", 64.0, "Claude 3.5 Sonnet"),
        ("2024-10-22", 49.0, "Claude 3.5 Sonnet updated"),
        ("2025-01-15", 72.5, "Claude 3.7 Sonnet estimated"),
    ]
    for date, value, notes in swe_data:
        tracker.add_datapoint("swe_bench", date, value, notes)
    
    # GPQA Diamond
    gpqa_data = [
        ("2024-03-04", 50.4, "Claude 3 Opus"),
        ("2024-06-20", 59.4, "Claude 3.5 Sonnet"),
        ("2024-10-22", 65.0, "Claude 3.5 Sonnet updated"),
        ("2025-01-15", 68.0, "Estimated current"),
    ]
    for date, value, notes in gpqa_data:
        tracker.add_datapoint("gpqa_diamond", date, value, notes)
    
    # FrontierMath
    frontier_data = [
        ("2024-09-01", 2.0, "GPT-4 baseline"),
        ("2024-12-20", 15.0, "o1 model"),
        ("2025-01-15", 17.0, "Estimated current"),
    ]
    for date, value, notes in frontier_data:
        tracker.add_datapoint("frontiermath", date, value, notes)
    
    # Inference costs (per 1M tokens)
    cost_data = [
        ("2024-03-04", 15.0, "Claude 3 Opus"),
        ("2024-06-20", 3.0, "Claude 3.5 Sonnet"),
        ("2024-10-22", 3.0, "Claude 3.5 Sonnet"),
        ("2025-01-15", 3.0, "Current Sonnet"),
    ]
    for date, value, notes in cost_data:
        tracker.add_datapoint("inference_cost", date, value, notes)
    
    # Training compute (log10 FLOPs)
    compute_data = [
        ("2023-03-14", 24.0, "GPT-4 (estimated)"),
        ("2024-03-04", 24.5, "Claude 3 Opus"),
        ("2024-06-20", 24.7, "Claude 3.5 Sonnet (est)"),
        ("2025-01-15", 25.0, "Frontier models (est)"),
    ]
    for date, value, notes in compute_data:
        tracker.add_datapoint("training_compute", date, value, notes)
    
    # LABOR METRICS - Based on BLS/FRED data
    print("[2/6] Loading labor market metrics...")
    
    # Prime-age labor force participation
    lfpr_data = [
        ("2024-01-01", 83.4, "FRED"),
        ("2024-04-01", 83.5, "FRED"),
        ("2024-07-01", 83.6, "FRED"),
        ("2024-10-01", 83.5, "FRED"),
        ("2025-01-01", 83.5, "FRED estimate"),
    ]
    for date, value, notes in lfpr_data:
        tracker.add_datapoint("prime_age_lfpr", date, value, notes)
    
    # Software developer employment (thousands)
    dev_employment = [
        ("2024-01-01", 1610, "BLS OEWS"),
        ("2024-04-01", 1615, "BLS OEWS"),
        ("2024-07-01", 1620, "BLS OEWS"),
        ("2024-10-01", 1625, "BLS OEWS"),
        ("2025-01-01", 1620, "BLS estimate"),
    ]
    for date, value, notes in dev_employment:
        tracker.add_datapoint("software_dev_employment", date, value, notes)
    
    # Tech sector average hours
    hours_data = [
        ("2024-01-01", 40.1, "BLS CES"),
        ("2024-04-01", 40.0, "BLS CES"),
        ("2024-07-01", 40.2, "BLS CES"),
        ("2024-10-01", 40.1, "BLS CES"),
        ("2025-01-01", 40.0, "BLS estimate"),
    ]
    for date, value, notes in hours_data:
        tracker.add_datapoint("tech_avg_hours", date, value, notes)
    
    # ROBOTICS METRICS
    print("[3/6] Loading robotics metrics...")
    
    # Waymo disengagements (miles per disengagement)
    waymo_data = [
        ("2022-12-31", 300000, "CA DMV 2022 report"),
        ("2023-12-31", 700000, "CA DMV 2023 report"),
        ("2024-12-31", 800000, "Estimated 2024"),
    ]
    for date, value, notes in waymo_data:
        tracker.add_datapoint("waymo_disengagements", date, value, notes)
    
    # Industrial robot installations (thousands/year)
    robot_data = [
        ("2022-12-31", 517, "IFR 2022"),
        ("2023-12-31", 553, "IFR 2023"),
        ("2024-12-31", 590, "IFR estimate 2024"),
    ]
    for date, value, notes in robot_data:
        tracker.add_datapoint("industrial_robot_installs", date, value, notes)
    
    # GEOPOLITICAL METRICS
    print("[4/6] Loading geopolitical metrics...")
    
    # Chip exports to China (billions USD per quarter)
    chip_exports = [
        ("2024-01-01", 4.5, "Pre-export controls"),
        ("2024-04-01", 3.2, "Export controls tightening"),
        ("2024-07-01", 2.5, "Export controls enforced"),
        ("2024-10-01", 2.3, "SEMI Q4 2024"),
        ("2025-01-01", 2.0, "Estimated Q1 2025"),
    ]
    for date, value, notes in chip_exports:
        tracker.add_datapoint("chip_exports_china", date, value, notes)
    
    # Taiwan strait incidents (90-day moving average)
    taiwan_data = [
        ("2024-01-01", 35, "Taiwan MoD baseline"),
        ("2024-04-01", 38, "Taiwan MoD"),
        ("2024-07-01", 42, "Taiwan MoD"),
        ("2024-10-01", 40, "Taiwan MoD"),
        ("2025-01-01", 45, "Taiwan MoD 90-day MA"),
    ]
    for date, value, notes in taiwan_data:
        tracker.add_datapoint("taiwan_incidents", date, value, notes)
    
    # CAPITAL CONCENTRATION METRICS
    print("[5/6] Loading capital concentration metrics...")
    
    # AI market cap / GDP ratio
    marketcap_data = [
        ("2024-01-01", 25.0, "NVDA+MSFT+GOOGL+OpenAI+Anthropic"),
        ("2024-04-01", 28.0, "Valuations rising"),
        ("2024-07-01", 29.0, "Continued growth"),
        ("2024-10-01", 30.0, "AI boom continues"),
        ("2025-01-01", 31.0, "Current estimate"),
    ]
    for date, value, notes in marketcap_data:
        tracker.add_datapoint("ai_marketcap_gdp_ratio", date, value, notes)
    
    # Gini coefficient (annual)
    gini_data = [
        ("2022-12-31", 0.488, "Census Bureau"),
        ("2023-12-31", 0.491, "Census Bureau"),
        ("2024-12-31", 0.494, "Estimated"),
    ]
    for date, value, notes in gini_data:
        tracker.add_datapoint("gini_coefficient", date, value, notes)
    
    # RESOURCE METRICS
    print("[6/6] Loading resource metrics...")
    
    # Data center electricity prices (cents per kWh)
    electricity_data = [
        ("2024-01-01", 4.8, "EIA industrial rates"),
        ("2024-04-01", 5.0, "EIA"),
        ("2024-07-01", 5.2, "EIA"),
        ("2024-10-01", 5.3, "EIA"),
        ("2025-01-01", 5.5, "EIA estimate"),
    ]
    for date, value, notes in electricity_data:
        tracker.add_datapoint("datacenter_electricity_price", date, value, notes)
    
    print("\n✓ Seed data loaded successfully")
    print(f"✓ Data saved to: {tracker.data_dir}")
    
    return tracker


def generate_example_report(tracker):
    """Generate and export example reports"""
    print("\nGenerating reports...")
    
    # Generate JSON report
    json_path = tracker.export_report(format="json")
    print(f"✓ JSON report: {json_path}")
    
    # Generate text report
    text_path = tracker.export_report(format="text")
    print(f"✓ Text report: {text_path}")
    
    # Print summary to console
    report = tracker.generate_report()
    print("\n" + "="*60)
    print("DASHBOARD SUMMARY")
    print("="*60)
    print(f"Total Metrics Tracked: {report['summary']['total_metrics']}")
    print(f"Critical Alerts: {report['summary']['critical_alerts']}")
    print(f"Warning Alerts: {report['summary']['warning_alerts']}")
    
    if report['alerts']:
        print("\n⚠ ALERTS:")
        for alert in report['alerts']:
            print(f"  [{alert['severity'].upper()}] {alert['metric']}: {alert['value']}")
    
    print("\nCATEGORY STATUS:")
    for category, metrics in report['categories'].items():
        metrics_with_data = sum(1 for m in metrics if m['status']['value'] is not None)
        print(f"  {category.upper()}: {metrics_with_data}/{len(metrics)} metrics have data")
    
    print("="*60)
    
    return report


def create_dashboard_json_for_html(tracker):
    """Create JSON file for HTML dashboard to load"""
    print("\nGenerating dashboard JSON for visualization...")
    
    # Get all data
    all_metrics = {}
    for metric_id in tracker.metrics_config.keys():
        data = tracker.get_metric_data(metric_id)
        if data:
            all_metrics[metric_id] = data
    
    # Save for HTML dashboard
    dashboard_json = tracker.data_dir / "dashboard_current.json"
    with open(dashboard_json, 'w') as f:
        json.dump({
            "last_updated": datetime.now().isoformat(),
            "metrics": all_metrics
        }, f, indent=2)
    
    print(f"✓ Dashboard data: {dashboard_json}")
    print("\nTo view dashboard:")
    print("  1. Open dashboard.html in a web browser")
    print("  2. It will load data from dashboard_current.json")


if __name__ == "__main__":
    print("="*60)
    print("AI/ECONOMIC TRACKING DASHBOARD - SETUP")
    print("="*60)
    
    # Initialize with seed data
    tracker = setup_dashboard_with_seed_data()
    
    # Generate reports
    report = generate_example_report(tracker)
    
    # Create dashboard JSON
    create_dashboard_json_for_html(tracker)
    
    print("\n" + "="*60)
    print("SETUP COMPLETE")
    print("="*60)
    print("\nNext steps:")
    print("  1. View text report in dashboard_data/ directory")
    print("  2. Open dashboard.html to see visualizations")
    print("  3. Update metrics with: tracker.add_datapoint()")
    print("  4. Set up automated data fetching (see data_fetchers.py)")
    print("\nExample usage:")
    print("  from ai_economic_dashboard import MetricTracker")
    print("  tracker = MetricTracker()")
    print("  tracker.add_datapoint('swe_bench', '2025-02-15', 75.0, 'New release')")
    print("  tracker.export_report(format='text')")
