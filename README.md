# 🔐🌰 Crypto Threat Intelligence Brief 🌰

> Real-time security monitoring and AI-powered threat intelligence for cryptocurrency exchanges and DeFi protocols

**Live Demo:** [http://89.167.25.248:8087](http://89.167.25.248:8087)

## Overview 🌰

Crypto Threat Intelligence Brief is an automated security monitoring system that tracks security events across cryptocurrency exchanges, blockchain protocols, and DeFi platforms. It provides weekly AI-generated intelligence reports to help security teams stay ahead of emerging threats.

Built using the [DN Institute Product Kit Template](https://github.com/1712n/product-kit-template), this tool fetches real-time catastrophic event data from the CPW API and generates actionable intelligence reports. 🌰

## Features 🌰

- **Automated Monitoring** 🌰: Weekly data collection from CPW API tracking crypto-specific security events
- **AI-Powered Analysis** 🌰: Claude AI analyzes security events to identify trends, key incidents, and recommendations
- **Clean Dashboard** 🌰: Modern, responsive web interface displaying threat intelligence
- **REST API** 🌰: JSON endpoints for programmatic access to events and reports
- **Severity Classification** 🌰: Automatic threat level assessment (low/medium/high/critical)
- **Historical Tracking** 🌰: 7-day rolling window of security events

## Technology Stack 🌰

- **Backend** 🌰: Python 3.12, Flask, Gunicorn
- **AI** 🌰: Anthropic Claude (Haiku for fast analysis)
- **Data Source** 🌰: CPW API via RapidAPI
- **Deployment** 🌰: Standalone service with automated weekly updates via GitHub Actions

## Installation & Setup 🌰

### Prerequisites 🌰

- Python 3.12+ 🌰
- RapidAPI account with CPW API subscription (Basic plan - 100 free requests/month) 🌰
- Anthropic API key (for AI analysis) 🌰

### Local Development

```bash
# Clone repository
git clone <repo-url>
cd crypto-threat-intel

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
export RAPIDAPI_KEY="your_rapidapi_key"
export ANTHROPIC_API_KEY="your_anthropic_key"
export PORT=8087

# Run the application
python app.py
```

Visit `http://localhost:8087` to view the dashboard.

### Production Deployment

```bash
# Install dependencies
pip install -r requirements.txt

# Start with Gunicorn
gunicorn -w 2 -b 0.0.0.0:8087 app:app
```

## API Endpoints

### `GET /`
Main dashboard with intelligence report visualization

### `GET /api/events`
Returns raw security events in JSON format

```json
[
  {
    "timestamp": "2026-02-09T14:32:00Z",
    "entity": "Binance",
    "description": "Multiple user reports of unusual account activity...",
    "severity": "medium"
  }
]
```

### `GET /api/report`
Returns AI-generated intelligence report

```json
{
  "summary": "Monitored 6 security events...",
  "severity": "critical",
  "key_incidents": [...],
  "trends": [...],
  "recommendations": [...]
}
```

### `GET /health`
Health check endpoint

## Customization

### Changing Monitored Entities

Edit `scripts/api-call.js` to customize what you're tracking:

```javascript
{
  entities: "cryptocurrency exchanges, blockchain protocols, DeFi platforms",
  topic: "security breach, hack, exploit, vulnerability",
  startTime,
  endTime
}
```

### Adjusting Time Range

Maximum 7-day range per API call:

```javascript
startTime.setDate(startTime.getDate() - 7)  // Last 7 days
```

## Automated Updates

The `.github/workflows/deploy.yml` workflow runs weekly to:
1. Fetch fresh security events from CPW API
2. Save to `data/events.json`
3. Trigger report regeneration

## Architecture

```
┌─────────────────┐
│  CPW API        │  Weekly security event data
│  (RapidAPI)     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  GitHub Actions │  Automated data fetch
│  (Weekly Cron)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  data/          │  JSON event storage
│  events.json    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Flask App      │  Web interface + API
│  + Claude AI    │  Intelligence generation
└─────────────────┘
```

## Use Cases

- **Security Teams**: Stay informed about emerging crypto threats
- **Exchange Operators**: Monitor competitor incidents and learn from their security failures
- **DeFi Protocols**: Track vulnerability patterns across the ecosystem
- **Researchers**: Analyze security trends in the crypto space
- **Investors**: Assess platform security before committing funds

## Why This Matters

The cryptocurrency ecosystem experiences frequent security incidents - from exchange hacks to smart contract exploits. This tool:

1. **Centralizes scattered intelligence** from multiple sources via CPW API
2. **Identifies patterns** humans might miss using AI analysis
3. **Saves time** by automating weekly report generation
4. **Provides actionable insights** with specific recommendations

## Complementary Tools

This project complements other security-focused tools:
- **Crypto Scorecard** ([demo](http://89.167.25.248:8089)) - Historical security ratings for exchanges
- **Crypto Security API** - Programmatic access to security data

## Contributing

Contributions welcome! Areas for improvement:
- Additional data sources beyond CPW API
- Enhanced AI prompts for deeper analysis
- Alert system for critical incidents
- Historical trend visualization

## License

MIT

## Acknowledgments

- Built with [DN Institute Product Kit Template](https://github.com/1712n/product-kit-template)
- Data from [CPW API](https://rapidapi.com/CPWatch/api/cpw-tracker)
- AI analysis by [Anthropic Claude](https://www.anthropic.com)

---

**Submission for DN Institute Bounty #489** • February 2026
