# AI/Economic Dashboard - Vercel Deployment Guide

## 🚀 Quick Deploy (5 Minutes)

### Prerequisites
- GitHub account
- Vercel account (free): https://vercel.com/signup

### Step 1: Get API Keys (Optional but Recommended)

#### FRED API Key (FREE - Highly Recommended)
1. Go to: https://fred.stlouisfed.org/
2. Click "My Account" → "API Keys"
3. Request API key (instant approval)
4. **Series we use:**
   - `LNS11300060` - Prime-age labor force participation
   - More can be added to `api/data.py`

#### BLS API Key (FREE - Optional)
1. Go to: https://www.bls.gov/developers/
2. Register for API access
3. Get API key via email
4. **Note:** BLS API is complex, we use manual updates for now

### Step 2: Deploy to Vercel

#### Option A: Deploy via GitHub (Recommended)

```bash
# 1. Create GitHub repo
git init
git add .
git commit -m "Initial commit"
gh repo create ai-dashboard --public
git push -u origin main

# 2. Connect to Vercel
# Go to: https://vercel.com/new
# Import your GitHub repository
# Vercel will auto-detect the configuration
```

#### Option B: Deploy via Vercel CLI

```bash
# Install Vercel CLI
npm install -g vercel

# Login
vercel login

# Deploy
cd vercel-dashboard
vercel

# Follow prompts:
# - Project name: ai-economic-dashboard
# - Framework: Other
# - Public directory: public

# Deploy to production
vercel --prod
```

### Step 3: Configure Environment Variables

In Vercel dashboard:
1. Go to your project → Settings → Environment Variables
2. Add:
   - `FRED_API_KEY` = your_fred_api_key
   - `BLS_API_KEY` = your_bls_api_key (optional)

Or via CLI:
```bash
vercel env add FRED_API_KEY
# Paste your key when prompted

vercel env add BLS_API_KEY
# Paste your key when prompted
```

### Step 4: Access Your Dashboard

Your dashboard will be live at:
```
https://your-project-name.vercel.app
```

## 📊 How It Works

### Auto-Updated Metrics (via API)
These fetch automatically when configured:
- ✅ Prime-age labor force participation (FRED)
- ⏳ Software developer employment (BLS - requires setup)

### Manual Update Metrics
These require you to edit `api/metrics.py`:
- SWE-bench scores (check leaderboards)
- GPQA Diamond scores (model announcements)
- FrontierMath scores (Epoch AI reports)
- Market capitalizations (Yahoo Finance)
- Taiwan incidents (Taiwan MoD reports)
- Chip exports (SEMI reports)
- Robotics data (quarterly/annual reports)

## 🔄 Updating Manual Metrics

### When to Update

**Daily:** Taiwan incidents (if tracking actively)
**Weekly:** Market data, model benchmarks (if new releases)
**Monthly:** FRED/BLS data (even if auto-fetched, verify)
**Quarterly:** Chip exports, robotics data
**Annually:** Gini coefficient

### How to Update

1. **Edit `api/metrics.py`:**

```python
# Find the metric in MANUAL_METRICS dict
"swe_bench": {
    "value": 75.0,  # ← Change this
    "date": "2025-02-15",  # ← And this
    "source": "Claude 4.0 Sonnet",  # ← And this
    # ... rest stays same
}
```

2. **Deploy update:**

```bash
# If using GitHub (automatic)
git add api/metrics.py
git commit -m "Update SWE-bench to 75.0%"
git push

# If using Vercel CLI
vercel --prod
```

3. **Refresh dashboard** - Changes appear immediately (5min cache)

## 📚 Data Sources Reference

### Check Daily/Weekly
| Metric | Source | URL |
|--------|--------|-----|
| SWE-bench | Leaderboard | https://www.swebench.com |
| Model announcements | Anthropic blog | https://www.anthropic.com/news |
| Taiwan incidents | Taiwan MoD | https://www.mnd.gov.tw |

### Check Monthly
| Metric | Source | URL |
|--------|--------|-----|
| Labor participation | FRED | https://fred.stlouisfed.org/series/LNS11300060 |
| Employment data | BLS | https://www.bls.gov/oes/ |
| Market caps | Yahoo Finance | https://finance.yahoo.com |
| Energy prices | EIA | https://www.eia.gov/electricity/monthly/ |

### Check Quarterly
| Metric | Source | URL |
|--------|--------|-----|
| Chip exports | SEMI | https://www.semi.org |
| Robotics | IFR | https://ifr.org |
| Autonomous vehicles | CA DMV | https://www.dmv.ca.gov |

### Check Annually
| Metric | Source | URL |
|--------|--------|-----|
| Gini coefficient | Census | https://www.census.gov/topics/income-poverty/income-inequality.html |

## 🔧 Advanced Configuration

### Adding New Metrics

Edit `api/metrics.py` and add to `MANUAL_METRICS`:

```python
"your_new_metric": {
    "value": 123.4,
    "date": "2025-02-15",
    "unit": "your_unit",  # e.g., "percentage", "billions_USD"
    "source": "Data source name",
    "url": "https://source.url",
    "threshold_warning": 100,  # Optional
    "threshold_critical": 150  # Optional
}
```

The dashboard will auto-detect and display it.

### Auto-Fetching More APIs

To add auto-fetching for other data sources, edit `api/data.py`:

```python
def fetch_your_data(self):
    """Fetch from some API"""
    try:
        import requests
        response = requests.get(
            "https://api.example.com/data",
            headers={"Authorization": f"Bearer {os.environ.get('YOUR_API_KEY')}"}
        )
        data = response.json()
        
        return {
            "your_metric": {
                "value": data["value"],
                "date": data["date"],
                "source": "API auto-fetch"
            }
        }
    except Exception as e:
        return {"error": str(e)}
```

Then add to `do_GET()` method.

### Custom Domain

In Vercel:
1. Go to Settings → Domains
2. Add your domain
3. Follow DNS configuration steps

## 📱 Mobile Access

Dashboard is mobile-responsive. Add to home screen:
- **iOS:** Safari → Share → Add to Home Screen
- **Android:** Chrome → Menu → Add to Home Screen

## 🔐 Security Notes

1. **API Keys:** Store in Vercel environment variables, never in code
2. **Public Dashboard:** Anyone with URL can view (by design)
3. **Edit Access:** Only you can update via GitHub/Vercel deploy

## 🐛 Troubleshooting

### "Failed to load data"
- Check Vercel deployment logs
- Verify API keys are set correctly
- Check `api/metrics.py` for syntax errors

### Metrics showing "null"
- You need to update `MANUAL_METRICS` in `api/metrics.py`
- Or configure API keys for auto-fetch

### Dashboard not updating after deploy
- Clear browser cache (Ctrl+Shift+R)
- Check Vercel deployment completed
- Wait 5 minutes for cache to expire

### CORS errors in browser console
- Check Vercel deployment is production
- Verify `Access-Control-Allow-Origin` headers in API

## 📊 Monitoring Dashboard Health

Check these regularly:
1. **Vercel Analytics:** See traffic and errors
2. **API Logs:** Vercel → Project → Functions → Logs
3. **Alert Count:** Should stay low unless thresholds actually crossed

## 🆙 Maintenance Schedule

### Weekly (5 minutes)
1. Check for model releases
2. Update Taiwan incidents if tracking
3. Quick scan of other sources

### Monthly (15 minutes)
1. Update FRED/BLS data (even if auto)
2. Calculate AI market cap ratio
3. Check energy prices
4. Review all metrics for accuracy

### Quarterly (30 minutes)
1. Update robotics data
2. Update chip export data
3. Review thresholds (still relevant?)

### Annually (1 hour)
1. Update Gini coefficient
2. Review all baseline values
3. Add new metrics if needed
4. Archive historical data

## 🔗 Integration Options

### Slack Notifications
Add to `api/metrics.py`:
```python
import requests

def send_slack_alert(alert):
    webhook_url = os.environ.get('SLACK_WEBHOOK_URL')
    requests.post(webhook_url, json={"text": alert['message']})
```

### Email Alerts
Use Vercel Edge Functions with email service (SendGrid, etc.)

### Export Data
Add endpoint to download JSON/CSV of historical data

## 📖 Further Reading

- Vercel Python Functions: https://vercel.com/docs/functions/serverless-functions/runtimes/python
- FRED API Docs: https://fred.stlouisfed.org/docs/api/
- BLS API Docs: https://www.bls.gov/developers/

## 🆘 Support

For issues:
1. Check this guide
2. Check Vercel deployment logs
3. Review API endpoint directly: `https://your-app.vercel.app/api/metrics`

## 🎯 Success Checklist

- [ ] Vercel account created
- [ ] FRED API key obtained
- [ ] Dashboard deployed
- [ ] Environment variables configured
- [ ] Manual metrics updated
- [ ] Dashboard loads without errors
- [ ] Bookmarked data sources
- [ ] Set calendar reminders for updates

Once complete, you have a live, auto-updating dashboard accessible from anywhere!
