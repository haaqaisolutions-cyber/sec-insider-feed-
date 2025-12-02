import json
from datetime import datetime, timedelta
from ephemeral_scraper import scrape_all_filings, generate_analysis

def calculate_time_until_midnight():
    """Calculate hours/minutes until midnight UTC"""
    now = datetime.utcnow()
    midnight = datetime(now.year, now.month, now.day) + timedelta(days=1)
    diff = midnight - now
    hours = diff.seconds // 3600
    minutes = (diff.seconds % 3600) // 60
    return hours, minutes

def build_ephemeral_site():
    """Build the complete ephemeral site"""
    
    print("🏗️  Building ephemeral site...")
    
    # Scrape the data
    filings = scrape_all_filings()
    analysis = generate_analysis(filings)
    
    # Calculate countdown
    hours, minutes = calculate_time_until_midnight()
    
    # Current time for display
    current_time = datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S UTC')
    
    # Build HTML
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SEC Insider Today • {datetime.utcnow().strftime('%Y-%m-%d')}</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ 
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto Mono', monospace;
            background: #0f0f23; color: #cccccc;
            line-height: 1.6; max-width: 1000px; margin: 0 auto; padding: 20px;
            border-left: 1px solid #333; border-right: 1px solid #333;
            min-height: 100vh;
        }}
        .terminal-header {{ 
            background: #1a1a2e; padding: 1.5rem; 
            border-bottom: 2px solid #00cc00; margin-bottom: 2rem;
            border-radius: 0 0 8px 8px;
        }}
        h1 {{ color: #00ff00; font-size: 1.8rem; margin-bottom: 0.5rem; }}
        .subtitle {{ color: #00cc00; font-size: 1rem; opacity: 0.9; }}
        .timestamp {{ 
            background: #2a2a3e; padding: 0.5rem 1rem; 
            border-radius: 4px; display: inline-block;
            margin-top: 0.5rem; font-family: 'Courier New', monospace;
        }}
        .ephemeral-warning {{ 
            background: #330000; color: #ff6666; 
            border: 1px solid #ff0000; padding: 1rem;
            border-radius: 6px; margin: 1.5rem 0;
            font-weight: bold;
        }}
        .ephemeral-warning::before {{ content: "⚠️ "; }}
        .stats-grid {{
            display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1rem; margin: 2rem 0;
        }}
        .stat-card {{
            background: #1e1e3e; padding: 1rem; border-radius: 6px;
            border: 1px solid #333355; text-align: center;
        }}
        .stat-number {{ color: #00ffff; font-size: 1.8rem; font-weight: bold; }}
        .stat-label {{ color: #8888cc; font-size: 0.9rem; }}
        .analysis-box {{
            background: #1a2a2a; padding: 1.5rem; border-radius: 8px;
            border-left: 4px solid #00aaaa; margin: 2rem 0;
            white-space: pre-wrap; font-family: 'Courier New', monospace;
            color: #aaffaa;
        }}
        .filing-list {{ margin: 2rem 0; }}
        .filing-item {{
            background: #2a2a3a; padding: 1rem; margin: 0.8rem 0;
            border-radius: 6px; border-left: 3px solid #0088ff;
            transition: transform 0.2s;
        }}
        .filing-item:hover {{ transform: translateX(5px); background: #3a3a4a; }}
        .ticker {{ 
            background: #0088ff; color: white; padding: 0.2rem 0.6rem;
            border-radius: 4px; font-weight: bold; margin-right: 0.5rem;
        }}
        .filing-date {{ color: #ffaa00; font-family: 'Courier New', monospace; }}
        .view-link {{ 
            color: #00ffaa; text-decoration: none; margin-left: 1rem;
            border: 1px solid #00ffaa; padding: 0.2rem 0.6rem;
            border-radius: 4px; font-size: 0.9rem;
        }}
        .view-link:hover {{ background: #00ffaa; color: #000; }}
        .countdown {{
            text-align: center; margin: 3rem 0; padding: 1.5rem;
            background: linear-gradient(135deg, #1a0033, #33001a);
            border-radius: 10px; border: 2px solid #ff00aa;
        }}
        .countdown-timer {{ 
            color: #ff00aa; font-size: 2.5rem; 
            font-family: 'Courier New', monospace; font-weight: bold;
            margin: 0.5rem 0;
        }}
        .countdown-label {{ color: #ff88cc; font-size: 1rem; }}
        footer {{
            text-align: center; margin-top: 3rem; padding-top: 2rem;
            border-top: 1px solid #333; color: #666;
            font-size: 0.9rem;
        }}
        @media (max-width: 768px) {{
            body {{ padding: 10px; }}
            .stats-grid {{ grid-template-columns: 1fr; }}
            .countdown-timer {{ font-size: 2rem; }}
        }}
    </style>
</head>
<body>
    <header class="terminal-header">
        <h1>🚀 SEC INSIDER TODAY</h1>
        <p class="subtitle">Ephemeral Intelligence Feed • AI/Cloud/Security Sector</p>
        <div class="timestamp">📡 LIVE @ {current_time}</div>
    </header>

    <div class="ephemeral-warning">
        EPHEMERAL INTELLIGENCE: This site self-destructs at midnight UTC.
        Tomorrow's build will completely replace all data. Save what you need now.
    </div>

    <div class="stats-grid">
        <div class="stat-card">
            <div class="stat-number">{len(filings)}</div>
            <div class="stat-label">Form 4 Filings</div>
        </div>
        <div class="stat-card">
            <div class="stat-number">{len(set(f["ticker"] for f in filings))}</div>
            <div class="stat-label">Companies</div>
        </div>
        <div class="stat-card">
            <div class="stat-number">24h</div>
            <div class="stat-label">Time Window</div>
        </div>
        <div class="stat-card">
            <div class="stat-number">Real-time</div>
            <div class="stat-label">SEC EDGAR Data</div>
        </div>
    </div>

    <div class="analysis-box">
{analysis}
    </div>

    <h2>📄 Recent Form 4 Filings</h2>
    <div class="filing-list">
'''

    # Add each filing
    for filing in filings:
        html += f'''
        <div class="filing-item">
            <span class="ticker">{filing['ticker']}</span>
            <span class="filing-date">{filing['filing_date']}</span>
            <span> • Form 4 Insider Filing</span>
            <a href="{filing['link']}" class="view-link" target="_blank">View on SEC.gov →</a>
        </div>
        '''

    # Add countdown
    html += f'''
    </div>

    <div class="countdown">
        <div class="countdown-label">⏳ EPHEMERAL COUNTDOWN</div>
        <div class="countdown-timer">{hours:02d}:{minutes:02d}</div>
        <div class="countdown-label">Until site reset at midnight UTC</div>
    </div>

    <footer>
        <p>🔍 Source: SEC EDGAR Database • Updates every 4 hours</p>
        <p>📊 Target companies: {", ".join(sorted(set(f["ticker"] for f in filings)) or ["NVDA", "MSFT", "GOOGL", "AMD", "SNOW", "CRM", "NOW", "PANW", "CRWD", "ZS"])}</p>
        <p>⚡ Built with Python + GitHub Actions + Netlify • No database, no tracking</p>
        <p>⚠️ Not financial advice • Data may be delayed • Always verify with official sources</p>
    </footer>

    <script>
        // Update countdown every minute
        function updateCountdown() {{
            const now = new Date();
            const midnight = new Date(now);
            midnight.setUTCHours(24, 0, 0, 0);
            
            const diff = midnight - now;
            const hours = Math.floor(diff / (1000 * 60 * 60));
            const minutes = Math.floor((diff % (1000 * 60 * 60)) / (1000 * 60));
            
            document.querySelector('.countdown-timer').textContent = 
                `${'{hours:02d}'}:${'{minutes:02d}'}`;
        }}
        
        setInterval(updateCountdown, 60000);
        updateCountdown();
        
        // Auto-refresh at 55 minutes past the hour
        setInterval(() => {{
            const now = new Date();
            if (now.getUTCMinutes() === 55) {{
                window.location.reload();
            }}
        }}, 60000);
    </script>
</body>
</html>'''
    
    # Write to file
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    
    # Save data for reference
    with open('data.json', 'w', encoding='utf-8') as f:
        json.dump({
            'last_updated': current_time,
            'filings': filings,
            'analysis': analysis
        }, f, indent=2)
    
    print(f"✅ Site built successfully!")
    print(f"   📁 index.html generated ({len(html)} bytes)")
    print(f"   📈 {len(filings)} filings included")
    print(f"   ⏳ Countdown: {hours}h {minutes}m until reset")
    print(f"   🌐 Open index.html in browser to preview")

if __name__ == "__main__":
    build_ephemeral_site()