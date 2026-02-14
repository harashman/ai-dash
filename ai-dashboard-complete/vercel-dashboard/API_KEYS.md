# 🔑 API Keys Guide - Get Your Keys in 10 Minutes

## Required APIs (Recommended)

### 1. FRED API (FREE - Get This First!) ⭐

**What it does:** Auto-fetches labor market data (prime-age labor force participation)

**Steps:**
1. Go to: https://fred.stlouisfed.org/
2. Click "My Account" (top right)
3. Create account (email + password)
4. After login: Account → API Keys
5. Click "Request API Key"
6. **Copy your key** (looks like: `abc123def456...`)

**Use in Vercel:**
```
Environment Variable: FRED_API_KEY
Value: your_key_here
```

**Test it:**
Visit: `https://api.stlouisfed.org/fred/series/observations?series_id=LNS11300060&api_key=YOUR_KEY&file_type=json&limit=1`

Should return JSON with latest labor data.

**Cost:** FREE (no credit card needed)
**Limits:** 120 requests/minute (more than enough)
**Series we use:**
- `LNS11300060` - Prime-age labor force participation
- Can add more from https://fred.stlouisfed.org/

---

## Optional APIs

### 2. BLS API (FREE - Optional)

**What it does:** Bureau of Labor Statistics data (employment, hours worked)

**Note:** BLS API is complex and rate-limited. For now, we use manual updates instead. But you can get a key if you want to implement auto-fetch.

**Steps:**
1. Go to: https://www.bls.gov/developers/
2. Click "Register"
3. Fill out form (name, email, why you need it)
4. Check email for key (arrives within hours)

**Use in Vercel:**
```
Environment Variable: BLS_API_KEY
Value: your_key_here
```

**Cost:** FREE
**Limits:** 
- Without key: 25 requests/day
- With key: 500 requests/day

**Why it's optional:**
- API is complicated (needs multi-step requests)
- Data updates monthly (manual is fine)
- Implementation requires more code

---

## APIs We DON'T Use (But You Could Add)

### Yahoo Finance
- No key needed for basic data
- Rate limited without key
- Could auto-fetch stock prices

### Alpha Vantage (Stock Data)
- FREE key: https://www.alphavantage.co/support/#api-key
- Could fetch NVDA, MSFT, GOOGL market caps
- 5 requests/minute, 500/day free tier

### News APIs (For Taiwan Incidents, etc.)
- NewsAPI: https://newsapi.org/ (FREE tier: 100 req/day)
- Could scrape Taiwan MoD reports
- Complex to implement reliably

---

## Quick Setup Summary

### Minimum Viable Setup (5 minutes):
1. ✅ Get FRED API key
2. ✅ Deploy to Vercel
3. ✅ Add FRED key to Vercel
4. ✅ Edit `api/metrics.py` with current data
5. ✅ Done!

### Enhanced Setup (15 minutes):
1. ✅ Get FRED API key
2. ⏳ Get BLS API key (wait for email)
3. ✅ Deploy to Vercel
4. ✅ Add both keys to Vercel
5. ✅ Implement BLS auto-fetch (edit `api/data.py`)
6. ✅ Edit `api/metrics.py` with current data

### Full Auto Setup (1 hour):
1. All of the above
2. Add Yahoo Finance fetcher
3. Add web scraper for SWE-bench
4. Add Taiwan MoD scraper
5. Set up Vercel Cron Jobs for daily updates

---

## How to Add API Keys to Vercel

### Via Dashboard:
1. Go to: https://vercel.com/dashboard
2. Select your project
3. Settings → Environment Variables
4. Click "Add"
5. Name: `FRED_API_KEY`
6. Value: `paste_your_key_here`
7. Select: Production, Preview, Development (all 3)
8. Save

### Via CLI:
```bash
vercel env add FRED_API_KEY production
# Paste key when prompted

vercel env add BLS_API_KEY production
# Paste key when prompted
```

### Verify Keys Work:
After adding, redeploy:
```bash
vercel --prod
```

Then check your API endpoint:
```
https://your-app.vercel.app/api/data
```

Should see FRED data auto-populated.

---

## API Key Security

### ✅ DO:
- Store in Vercel environment variables
- Never commit to GitHub
- Use `.env.local` for local testing (gitignored)
- Rotate keys if exposed

### ❌ DON'T:
- Put keys in code
- Commit `.env` files
- Share keys publicly
- Use keys in frontend JavaScript

---

## Testing Your Keys Locally

Create `.env.local` (gitignored):
```bash
FRED_API_KEY=your_key_here
BLS_API_KEY=your_key_here
```

Test:
```bash
# Install Vercel CLI
npm install -g vercel

# Run locally
vercel dev

# Visit: http://localhost:3000
```

Your API keys will be loaded from `.env.local`

---

## Troubleshooting

### "401 Unauthorized" in API response
- Check API key is correct
- Verify key is set in Vercel (not just locally)
- Check key hasn't expired (FRED keys don't expire)

### "Rate limit exceeded"
- FRED: You're making >120 req/min (unlikely)
- BLS: You hit daily limit (500 with key, 25 without)
- Solution: Add caching (5-minute cache already in code)

### API returns empty data
- Check series ID is correct
- Verify API endpoint URL
- Test key directly in browser first

---

## Cost Summary

| API | Cost | Limit | What You Get |
|-----|------|-------|--------------|
| FRED | FREE | 120/min | Labor market data |
| BLS | FREE | 500/day with key | Employment data |
| Vercel | FREE | Hobby tier sufficient | Hosting |
| **Total** | **$0/month** | - | Full dashboard |

**Paid alternative:**
- Vercel Pro: $20/month (not needed for this)
- Alpha Vantage: $50/month (premium data, not needed)

---

## Next Steps After Getting Keys

1. ✅ Got FRED key → Add to Vercel → Redeploy
2. ✅ Dashboard now auto-fetches labor data
3. ✅ Update manual metrics in `api/metrics.py`
4. ✅ Set calendar reminder to check weekly
5. ✅ Bookmark data sources for manual updates

---

## Quick Reference

**FRED API Key:** https://fred.stlouisfed.org/ → My Account → API Keys
**BLS Registration:** https://www.bls.gov/developers/ → Register
**Vercel Env Vars:** Dashboard → Project → Settings → Environment Variables
**Test FRED:** https://api.stlouisfed.org/fred/series/observations?series_id=LNS11300060&api_key=YOUR_KEY&file_type=json&limit=1

That's it! With just a FRED key, you get auto-updating labor data. Everything else can be manually updated.
