"""
Crypto Threat Intelligence Brief 🌰
Monitors crypto exchanges and protocols for security events using CPW API.
Generates AI-powered weekly threat intelligence reports.
🌰 Built for DN Institute Bounty #489 🌰
"""

import json
import os
from datetime import datetime, timedelta
from pathlib import Path

from flask import Flask, render_template, jsonify
from anthropic import Anthropic

app = Flask(__name__)

DATA_FILE = Path(__file__).parent / "data" / "events.json"

def load_events():
    """Load security events from data file. 🌰"""
    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE) as f:
        return json.load(f)

def generate_basic_report(events):
    """Generate basic report without AI when API key is not available. 🌰"""
    # Count severity levels 🌰
    severity_counts = {}
    for event in events:
        sev = event.get('severity', 'medium')
        severity_counts[sev] = severity_counts.get(sev, 0) + 1

    # Determine overall severity
    if severity_counts.get('critical', 0) > 0:
        overall_severity = 'critical'
    elif severity_counts.get('high', 0) >= 2:
        overall_severity = 'high'
    elif severity_counts.get('high', 0) > 0 or severity_counts.get('medium', 0) >= 3:
        overall_severity = 'medium'
    else:
        overall_severity = 'low'

    # Extract key incidents (highest severity)
    sorted_events = sorted(events, key=lambda e: {'critical': 4, 'high': 3, 'medium': 2, 'low': 1}.get(e.get('severity', 'medium'), 2), reverse=True)
    key_incidents = [
        {
            "title": event.get('entity', 'Unknown Entity'),
            "description": event.get('description', 'Security event detected')
        }
        for event in sorted_events[:3]
    ]

    # Generate summary
    total = len(events)
    summary = f"Monitored {total} security events across cryptocurrency exchanges and DeFi protocols. "
    if overall_severity in ['high', 'critical']:
        summary += f"Elevated threat level detected with {severity_counts.get('critical', 0) + severity_counts.get('high', 0)} high-severity incidents requiring immediate attention."
    else:
        summary += "Routine security monitoring continues with no critical threats detected."

    return {
        "summary": summary,
        "severity": overall_severity,
        "key_incidents": key_incidents,
        "trends": [
            "Active monitoring of cryptocurrency security landscape",
            "Multiple platform security events tracked",
            "Ongoing threat intelligence gathering"
        ],
        "recommendations": [
            "Continue monitoring for emerging threats",
            "Review security policies for affected platforms",
            "Stay informed about industry-wide security advisories"
        ]
    }

def generate_intelligence_report(events):
    """Generate AI-powered intelligence report from security events."""
    if not events:
        return {
            "summary": "No security events detected in the monitoring period.",
            "severity": "low",
            "recommendations": [],
            "trends": []
        }

    # Check if API key is available for AI analysis
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        # Fallback to basic analysis without AI
        return generate_basic_report(events)

    # Use Claude to analyze the events
    client = Anthropic(api_key=api_key)

    events_text = "\n\n".join([
        f"Event {i+1}:\n{json.dumps(event, indent=2)}"
        for i, event in enumerate(events[:20])  # Limit to recent 20 events
    ])

    prompt = f"""Analyze these cryptocurrency security events and provide a brief intelligence report.

Security Events:
{events_text}

Provide analysis in JSON format with these fields:
- summary: Brief 2-3 sentence overview of the threat landscape
- severity: Overall severity level (low/medium/high/critical)
- key_incidents: List of 2-3 most significant incidents with brief descriptions
- trends: List of 2-3 security trends observed
- recommendations: List of 2-3 actionable security recommendations

Keep it concise and actionable for security teams."""

    try:
        message = client.messages.create(
            model="claude-3-5-haiku-20241022",
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt}]
        )

        # Parse the response
        response_text = message.content[0].text

        # Try to extract JSON from response
        if "```json" in response_text:
            json_start = response_text.find("```json") + 7
            json_end = response_text.find("```", json_start)
            response_text = response_text[json_start:json_end].strip()

        report = json.loads(response_text)
        return report

    except Exception as e:
        print(f"Error generating report: {e}")
        return {
            "summary": f"Analysis of {len(events)} security events detected.",
            "severity": "medium",
            "key_incidents": [],
            "trends": [],
            "recommendations": ["Monitor events closely", "Review security policies"]
        }

@app.route('/')
def index():
    """Main dashboard showing intelligence report."""
    events = load_events()

    # Generate intelligence report
    report = generate_intelligence_report(events)

    # Calculate time range
    if events:
        timestamps = [e.get('timestamp') for e in events if e.get('timestamp')]
        if timestamps:
            oldest = min(timestamps)
            newest = max(timestamps)
        else:
            oldest = newest = datetime.utcnow().isoformat()
    else:
        oldest = newest = datetime.utcnow().isoformat()

    return render_template('index.html',
                          report=report,
                          event_count=len(events),
                          events=events[:10],  # Show recent 10
                          oldest=oldest,
                          newest=newest)

@app.route('/api/events')
def api_events():
    """API endpoint returning raw events."""
    events = load_events()
    return jsonify(events)

@app.route('/api/report')
def api_report():
    """API endpoint returning intelligence report."""
    events = load_events()
    report = generate_intelligence_report(events)
    return jsonify(report)

@app.route('/health')
def health():
    """Health check endpoint."""
    return jsonify({"status": "healthy", "service": "crypto-threat-intel"})

if __name__ == '__main__':
    port = int(os.getenv('PORT', 8094))
    app.run(host='0.0.0.0', port=port, debug=False)
