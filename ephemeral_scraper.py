import requests
import json
from datetime import datetime, timedelta
import pytz

# SEC API requires a User-Agent header
HEADERS = {
    'User-Agent': 'SEC-Insider-Today/1.0 (contact@yourdomain.com)',
    'Accept': 'application/json'
}

# Focus on these tech companies (their CIK numbers)
COMPANY_MAP = {
    'NVDA': '0001045810',  # NVIDIA
    'MSFT': '0000789019',  # Microsoft
    'GOOGL': '0001652044', # Alphabet
    'AMD': '0000002488',   # AMD
    'SNOW': '0001640147',  # Snowflake
    'CRM': '0001108524',   # Salesforce
    'NOW': '0001373715',   # ServiceNow
    'PANW': '0001327567',  # Palo Alto Networks
    'CRWD': '0001535527',  # CrowdStrike
    'ZS': '0001713683',    # Zscaler
}

def get_company_filings(ticker, cik):
    """Get recent filings for a specific company"""
    try:
        # SEC submissions API
        url = f"https://data.sec.gov/submissions/CIK{cik.zfill(10)}.json"
        response = requests.get(url, headers=HEADERS, timeout=10)
        
        if response.status_code != 200:
            print(f"  ❌ {ticker}: API error {response.status_code}")
            return []
        
        data = response.json()
        recent = data.get('filings', {}).get('recent', {})
        
        # Get current UTC time minus 24 hours
        cutoff = datetime.now(pytz.UTC) - timedelta(hours=24)
        
        filings = []
        forms = recent.get('form', [])
        dates = recent.get('filingDate', [])
        accession_numbers = recent.get('accessionNumber', [])
        
        for i in range(min(50, len(forms))):  # Check last 50 filings
            if forms[i] == '4':  # Form 4 = Insider Trading
                try:
                    filing_date = datetime.strptime(dates[i], '%Y-%m-%d').replace(tzinfo=pytz.UTC)
                    if filing_date > cutoff:
                        # Build SEC filing URL
                        acc_no = accession_numbers[i].replace('-', '')
                        document = recent.get('primaryDocument', [''])[i]
                        
                        filings.append({
                            'ticker': ticker,
                            'cik': cik,
                            'filing_date': dates[i],
                            'form': forms[i],
                            'accession_number': accession_numbers[i],
                            'link': f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc_no}/{document}",
                            'title': recent.get('primaryDocDescription', ['Form 4'])[i]
                        })
                except Exception as e:
                    continue
        
        if filings:
            print(f"  ✅ {ticker}: Found {len(filings)} Form 4 filings")
        return filings
        
    except Exception as e:
        print(f"  ❌ {ticker}: Error - {str(e)[:50]}")
        return []

def scrape_all_filings():
    """Scrape Form 4 filings for all target companies"""
    print("🚀 Starting SEC Insider scrape...")
    print(f"📅 Time range: Last 24 hours (until {datetime.now(pytz.UTC).strftime('%Y-%m-%d %H:%M UTC')})")
    print("-" * 50)
    
    all_filings = []
    
    for ticker, cik in COMPANY_MAP.items():
        filings = get_company_filings(ticker, cik)
        all_filings.extend(filings)
    
    # Sort by date (newest first)
    all_filings.sort(key=lambda x: x['filing_date'], reverse=True)
    
    print("-" * 50)
    print(f"🎯 Total filings found: {len(all_filings)}")
    
    return all_filings[:15]  # Return top 15 most recent

def generate_analysis(filings):
    """Generate summary analysis"""
    if not filings:
        return "No insider trading filings detected in the last 24 hours for target tech companies."
    
    # Group by ticker
    ticker_count = {}
    for f in filings:
        ticker_count[f['ticker']] = ticker_count.get(f['ticker'], 0) + 1
    
    # Build summary
    analysis_lines = []
    analysis_lines.append(f"📊 **Summary**: {len(filings)} total Form 4 filings across {len(ticker_count)} companies")
    analysis_lines.append("")
    
    for ticker, count in sorted(ticker_count.items(), key=lambda x: x[1], reverse=True):
        analysis_lines.append(f"• **{ticker}**: {count} filing{'s' if count > 1 else ''}")
    
    analysis_lines.append("")
    analysis_lines.append("🔍 **Key Insight**: Form 4 filings report insider transactions (buys/sells) within 2 business days.")
    analysis_lines.append("   Multiple filings for a single ticker may indicate coordinated insider activity.")
    
    return "\n".join(analysis_lines)

if __name__ == "__main__":
    # Test the scraper
    filings = scrape_all_filings()
    
    if filings:
        print("\n📋 Sample filings:")
        for i, f in enumerate(filings[:3], 1):
            print(f"  {i}. {f['ticker']} - {f['filing_date']} - {f['link'][:80]}...")
        
        # Save to test file
        with open('test_output.json', 'w') as f:
            json.dump(filings, f, indent=2)
        print("\n💾 Test output saved to test_output.json")
    else:
        print("\n⚠️ No filings found in test run.")