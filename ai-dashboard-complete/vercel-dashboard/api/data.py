"""
Serverless function to fetch and aggregate all dashboard metrics
Runs on Vercel, fetches latest data from public APIs
"""

from http.server import BaseHTTPRequestHandler
import json
import os
from datetime import datetime, timedelta
from urllib import request, parse, error
import time

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            # Get API keys from environment
            fred_api_key = os.environ.get('FRED_API_KEY', '')
            bls_api_key = os.environ.get('BLS_API_KEY', '')
            
            # Aggregate all data
            data = {
                "timestamp": datetime.now().isoformat(),
                "status": "success",
                "metrics": {}
            }
            
            # CAPABILITY METRICS (mostly manual/scraped)
            data["metrics"]["capability"] = self.fetch_capability_metrics()
            
            # LABOR METRICS (FRED + BLS APIs)
            if fred_api_key:
                data["metrics"]["labor"] = self.fetch_labor_metrics(fred_api_key, bls_api_key)
            else:
                data["metrics"]["labor"] = {"error": "FRED_API_KEY not configured"}
            
            # GEOPOLITICAL (scraped from public sources)
            data["metrics"]["geopolitical"] = self.fetch_geopolitical_metrics()
            
            # MARKET DATA (public APIs, no key needed)
            data["metrics"]["market"] = self.fetch_market_metrics()
            
            # ROBOTICS (cached/manual updates)
            data["metrics"]["robotics"] = self.get_robotics_baseline()
            
            # Send response
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(data, indent=2).encode())
            
        except Exception as e:
            self.send_response(500)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            error_data = {
                "status": "error",
                "message": str(e),
                "timestamp": datetime.now().isoformat()
            }
            self.wfile.write(json.dumps(error_data).encode())
    
    def fetch_capability_metrics(self):
        """
        Capability metrics are mostly from model releases
        We'll scrape some public leaderboards or use cached values
        """
        # These update slowly (monthly), so we can cache or manually update
        return {
            "swe_bench": {
                "value": None,
                "date": None,
                "source": "manual_update_needed",
                "instructions": "Check https://www.swebench.com leaderboard"
            },
            "gpqa_diamond": {
                "value": None,
                "date": None,
                "source": "manual_update_needed",
                "instructions": "Check model announcement blogs"
            },
            "frontiermath": {
                "value": None,
                "date": None,
                "source": "manual_update_needed",
                "instructions": "Check Epoch AI reports"
            },
            "inference_cost": {
                "value": 3.0,  # Claude Sonnet current
                "date": "2025-01-15",
                "source": "anthropic_pricing",
                "url": "https://www.anthropic.com/pricing"
            }
        }
    
    def fetch_labor_metrics(self, fred_key, bls_key):
        """Fetch labor market data from FRED and BLS"""
        metrics = {}
        
        # FRED: Prime-age labor force participation
        try:
            series_id = "LNS11300060"
            url = f"https://api.stlouisfed.org/fred/series/observations"
            params = {
                "series_id": series_id,
                "api_key": fred_key,
                "file_type": "json",
                "sort_order": "desc",
                "limit": 1
            }
            
            query_string = parse.urlencode(params)
            full_url = f"{url}?{query_string}"
            
            with request.urlopen(full_url, timeout=10) as response:
                result = json.loads(response.read())
                if "observations" in result and len(result["observations"]) > 0:
                    obs = result["observations"][0]
                    metrics["prime_age_lfpr"] = {
                        "value": float(obs["value"]),
                        "date": obs["date"],
                        "source": "FRED",
                        "series_id": series_id
                    }
        except Exception as e:
            metrics["prime_age_lfpr"] = {"error": str(e)}
        
        # BLS data (if API key available)
        if bls_key:
            try:
                # BLS API for software developer employment
                # This is more complex - simplified here
                metrics["software_employment"] = {
                    "value": None,
                    "source": "bls_api_requires_setup",
                    "note": "BLS API is complex, see manual fetch"
                }
            except Exception as e:
                metrics["software_employment"] = {"error": str(e)}
        else:
            metrics["software_employment"] = {
                "error": "BLS_API_KEY not configured"
            }
        
        return metrics
    
    def fetch_geopolitical_metrics(self):
        """Fetch geopolitical metrics from public sources"""
        return {
            "taiwan_incidents": {
                "value": None,
                "source": "manual_update",
                "note": "Track from Taiwan MoD daily reports",
                "url": "https://www.mnd.gov.tw"
            },
            "chip_exports": {
                "value": None,
                "source": "manual_update",
                "note": "SEMI quarterly reports",
                "url": "https://www.semi.org"
            }
        }
    
    def fetch_market_metrics(self):
        """Fetch market data - uses public APIs (no key needed for basic data)"""
        metrics = {}
        
        # Simple market cap approximation
        # In production, you'd use Yahoo Finance API or similar
        try:
            # Placeholder - real implementation would fetch from Yahoo Finance API
            metrics["ai_marketcap_gdp_ratio"] = {
                "value": None,
                "source": "manual_calculation",
                "note": "Calculate: (NVDA + MSFT + GOOGL + Anthropic + OpenAI) / US_GDP",
                "components": {
                    "nvda": "Check Yahoo Finance",
                    "msft": "Check Yahoo Finance",
                    "googl": "Check Yahoo Finance",
                    "anthropic": "~$350B (estimated)",
                    "openai": "~$300B (estimated)",
                    "us_gdp": "~$28T"
                }
            }
        except Exception as e:
            metrics["ai_marketcap_gdp_ratio"] = {"error": str(e)}
        
        return metrics
    
    def get_robotics_baseline(self):
        """Robotics data updates slowly (quarterly/annually)"""
        return {
            "waymo_disengagements": {
                "value": 800000,
                "date": "2024-12-31",
                "source": "CA_DMV_2024_estimate",
                "note": "Updated from CA DMV annual reports"
            },
            "industrial_robots": {
                "value": 590000,
                "date": "2024-12-31",
                "source": "IFR_2024_estimate",
                "note": "Updated from IFR annual reports"
            }
        }
