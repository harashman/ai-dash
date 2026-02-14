# AI/Economic Tracking Dashboard - Live Web App

A real-time dashboard tracking critical AI development and economic impact metrics, auto-deployed to Vercel.

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/yourusername/ai-dashboard)

## 🌐 Live Demo

Visit: `https://your-app.vercel.app` (after deployment)

## ✨ Features

- **Auto-updating metrics** from FRED, BLS, and other APIs
- **Manual update system** for metrics without APIs
- **Threshold alerts** for critical levels
- **Mobile-responsive** design
- **Zero maintenance** hosting on Vercel
- **5-minute setup** with free tier

## 📊 Metrics Tracked

### Capability (AI Performance)
- SWE-bench scores (coding ability)
- GPQA Diamond (PhD-level reasoning)
- FrontierMath (novel mathematics)
- Inference costs
- Training compute

### Labor Market
- Software developer employment
- Prime-age labor force participation (auto-updated via FRED)
- Tech sector working hours

### Robotics
- Waymo autonomous vehicle reliability
- Industrial robot installations

### Geopolitical
- Semiconductor exports to China
- Taiwan Strait incidents

### Capital & Resources
- AI company market cap / GDP ratio
- Gini coefficient (inequality)
- Data center electricity prices

## 🚀 Quick Start

### 1. Get API Keys (5 minutes)

**FRED (Required for auto-updates):**
1. Visit: https://fred.stlouisfed.org/
2. Create account → API Keys
3. Copy your key

**BLS (Optional):**
1. Visit: https://www.bls.gov/developers/
2. Register for access
3. Receive key via email

### 2. Deploy to Vercel (3 clicks)

**Option A: Deploy Button**
Click the deploy button above and follow prompts.

**Option B: Manual Deploy**
```bash
# Install Vercel CLI
npm install -g vercel

# Clone/navigate to this repo
cd vercel-dashboard

# Login to Vercel
vercel login

# Deploy
vercel --prod
```

### 3. Configure Environment Variables

In Vercel dashboard (Settings → Environment Variables):
- `FRED_API_KEY` = `your_fred_key_here`
- `BLS_API_KEY` = `your_bls_key_here` (optional)

Or via CLI:
```bash
vercel env add FRED_API_KEY production
# Paste key when prompted
```

### 4. Done!

Your dashboard is live at: `https://your-project.vercel.app`

## 🔄 Updating Metrics

### Auto-Updated (When Configured)
- Prime-age labor force participation (FRED API)

### Manual Updates (Edit `api/metrics.py`)

When new data available:

```python
# 1. Edit api/metrics.py
"swe_bench": {
    "value": 75.0,  # ← Update this
    "date": "2025-02-15",  # ← And this
    "source": "Claude 4.0",  # ← And this
    ...
}

# 2. Deploy
git add api/metrics.py
git commit -m "Update SWE-bench score"
git push

# Vercel auto-deploys on push
```

## 📅 Update Schedule

| Frequency | Metrics | Time Required |
|-----------|---------|---------------|
| Daily | Taiwan incidents (optional) | 1 min |
| Weekly | Model benchmarks, market caps | 5 min |
| Monthly | Labor data, energy prices | 15 min |
| Quarterly | Chip exports, robotics | 30 min |
| Annually | Gini coefficient | 5 min |

## 📁 Project Structure

```
vercel-dashboard/
├── api/
│   ├── data.py          # Auto-fetch from APIs (FRED, etc.)
│   └── metrics.py       # Manual metrics (edit to update)
├── public/
│   └── index.html       # Dashboard frontend
├── DEPLOY.md            # Detailed deployment guide
├── vercel.json          # Vercel configuration
├── requirements.txt     # Python dependencies
└── package.json         # Project metadata
```

## 🎯 Data Sources

All data sources linked in dashboard UI:

- **SWE-bench**: https://www.swebench.com
- **FRED**: https://fred.stlouisfed.org/series/LNS11300060
- **BLS**: https://www.bls.gov/oes/
- **Epoch AI**: https://epochai.org
- **Taiwan MoD**: https://www.mnd.gov.tw
- **SEMI**: https://www.semi.org
- **IFR**: https://ifr.org

## 🔧 Customization

### Add New Metric

Edit `api/metrics.py`:

```python
"your_metric": {
    "value": 123.4,
    "date": "2025-02-15",
    "unit": "percentage",
    "source": "Your Source",
    "url": "https://source.url",
    "threshold_warning": 100,
    "threshold_critical": 150
}
```

Dashboard auto-detects and displays it.

### Change Thresholds

Edit threshold values in `api/metrics.py`:

```python
"threshold_warning": 85,    # ← Adjust
"threshold_critical": 95,   # ← Adjust
```

### Add Auto-Fetch API

Edit `api/data.py` and add new fetch function.

## 🐛 Troubleshooting

**Dashboard shows "Loading..." forever:**
- Check Vercel deployment logs
- Verify `api/metrics.py` has no syntax errors
- Check browser console for errors

**Metrics show "null":**
- Edit `api/metrics.py` and update values
- Redeploy to Vercel

**FRED data not updating:**
- Verify `FRED_API_KEY` environment variable is set
- Check API key is valid
- Check Vercel function logs

**Detailed troubleshooting:** See `DEPLOY.md`

## 📊 Interpreting Results

### Threshold Alerts

**Green (Normal):** All clear
**Yellow (Warning):** Approaching critical level
**Red (Critical):** Threshold crossed, attention needed

### Key Indicators

- **SWE-bench >90%**: Junior dev replacement level
- **LFPR <80%**: Labor market crisis
- **Taiwan >100/day**: High war risk
- **AI/GDP >50%**: Economic vortex confirmed

## 🔐 Security

- API keys stored in Vercel environment variables
- Dashboard is public (anyone with URL can view)
- Only you can update (via deploy)

## 📱 Mobile

Fully responsive. Add to home screen for app-like experience.

## 🆙 Maintenance

**Low maintenance required:**
- Auto-updates via FRED API (configured)
- Manual updates: 5-30 min/month
- Zero hosting maintenance (Vercel handles it)

## 📖 Documentation

- **Quick Start**: This README
- **Deployment Guide**: `DEPLOY.md`
- **API Reference**: Comments in `api/*.py`

## 🤝 Contributing

To contribute:
1. Fork repo
2. Make changes
3. Test locally with `vercel dev`
4. Submit pull request

## 📄 License

This is a personal tracking tool. Data sources have their own licenses.

## 🆘 Support

1. Check `DEPLOY.md` for detailed guides
2. Review Vercel deployment logs
3. Check API endpoint: `https://your-app.vercel.app/api/metrics`

## 🎉 Success Checklist

- [ ] Deployed to Vercel
- [ ] FRED API key configured
- [ ] Dashboard loads without errors
- [ ] Manual metrics updated
- [ ] Bookmarked for regular visits
- [ ] Calendar reminders set for updates

---

**Next Steps:**
1. Visit your live dashboard
2. Bookmark data source URLs
3. Set calendar reminders for updates
4. Share with others tracking these trends

**Questions?** See `DEPLOY.md` for comprehensive guides.
