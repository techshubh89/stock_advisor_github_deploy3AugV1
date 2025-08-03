# Sample data for testing Shubh's Stock Agent

SAMPLE_STOCK_DATA = {
    'RELIANCE.NS': {
        'name': 'Reliance Industries Limited',
        'sector': 'Oil & Gas',
        'current_price': 2450.75,
        'change_pct': 2.34,
        'rsi': 65.2,
        'pe_ratio': 18.5,
        'roe': 0.12,
        'debt_to_equity': 0.45,
        'market_cap': 1650000000000,
        'volume': 2500000,
        'risk_profile': 'Medium',
        'entry_price': 2400.00,
        'suggested_amount': 25000,
        'stop_loss': 2208.00,
        'holding_duration': '5-7 days',
        'rationale': 'Strong fundamentals with good ROE. Technical indicators show positive momentum.'
    },
    
    'TCS.NS': {
        'name': 'Tata Consultancy Services Limited',
        'sector': 'Technology',
        'current_price': 3850.50,
        'change_pct': -1.25,
        'rsi': 45.8,
        'pe_ratio': 28.2,
        'roe': 0.35,
        'debt_to_equity': 0.12,
        'market_cap': 1400000000000,
        'volume': 1800000,
        'risk_profile': 'Low',
        'entry_price': 3800.00,
        'suggested_amount': 37500,
        'stop_loss': 3610.00,
        'holding_duration': '10-15 days',
        'rationale': 'Excellent ROE and low debt. Undervalued compared to peers.'
    },
    
    'HDFCBANK.NS': {
        'name': 'HDFC Bank Limited',
        'sector': 'Banking',
        'current_price': 1650.25,
        'change_pct': 0.85,
        'rsi': 72.5,
        'pe_ratio': 22.1,
        'roe': 0.18,
        'debt_to_equity': 0.85,
        'market_cap': 950000000000,
        'volume': 3200000,
        'risk_profile': 'Medium',
        'entry_price': 1620.00,
        'suggested_amount': 25000,
        'stop_loss': 1490.40,
        'holding_duration': '3-5 days',
        'rationale': 'RSI approaching overbought levels. Consider waiting for pullback.'
    },
    
    'INFY.NS': {
        'name': 'Infosys Limited',
        'sector': 'Technology',
        'current_price': 1420.75,
        'change_pct': 3.45,
        'rsi': 58.9,
        'pe_ratio': 24.8,
        'roe': 0.28,
        'debt_to_equity': 0.08,
        'market_cap': 580000000000,
        'volume': 2100000,
        'risk_profile': 'Low',
        'entry_price': 1380.00,
        'suggested_amount': 37500,
        'stop_loss': 1311.00,
        'holding_duration': '7-10 days',
        'rationale': 'Strong momentum with excellent fundamentals. Good entry opportunity.'
    },
    
    'ICICIBANK.NS': {
        'name': 'ICICI Bank Limited',
        'sector': 'Banking',
        'current_price': 920.50,
        'change_pct': -2.15,
        'rsi': 35.2,
        'pe_ratio': 16.8,
        'roe': 0.15,
        'debt_to_equity': 0.92,
        'market_cap': 650000000000,
        'volume': 4500000,
        'risk_profile': 'Medium',
        'entry_price': 900.00,
        'suggested_amount': 25000,
        'stop_loss': 828.00,
        'holding_duration': '5-7 days',
        'rationale': 'Oversold conditions with attractive P/E ratio. Banking sector recovery expected.'
    },
    
    'HINDUNILVR.NS': {
        'name': 'Hindustan Unilever Limited',
        'sector': 'FMCG',
        'current_price': 2850.00,
        'change_pct': 1.25,
        'rsi': 62.4,
        'pe_ratio': 45.2,
        'roe': 0.22,
        'debt_to_equity': 0.15,
        'market_cap': 680000000000,
        'volume': 1200000,
        'risk_profile': 'Low',
        'entry_price': 2800.00,
        'suggested_amount': 37500,
        'stop_loss': 2660.00,
        'holding_duration': '10-15 days',
        'rationale': 'Defensive stock with consistent performance. High P/E justified by strong brand value.'
    },
    
    'ITC.NS': {
        'name': 'ITC Limited',
        'sector': 'FMCG',
        'current_price': 420.75,
        'change_pct': 0.50,
        'rsi': 55.8,
        'pe_ratio': 18.9,
        'roe': 0.25,
        'debt_to_equity': 0.05,
        'market_cap': 520000000000,
        'volume': 8500000,
        'risk_profile': 'Low',
        'entry_price': 415.00,
        'suggested_amount': 37500,
        'stop_loss': 394.25,
        'holding_duration': '10-15 days',
        'rationale': 'Excellent fundamentals with low debt. Dividend yield attractive.'
    },
    
    'SBIN.NS': {
        'name': 'State Bank of India',
        'sector': 'Banking',
        'current_price': 680.25,
        'change_pct': -1.85,
        'rsi': 42.1,
        'pe_ratio': 12.5,
        'roe': 0.12,
        'debt_to_equity': 1.15,
        'market_cap': 610000000000,
        'volume': 12000000,
        'risk_profile': 'High',
        'entry_price': 650.00,
        'suggested_amount': 15000,
        'stop_loss': 572.00,
        'holding_duration': '1-3 days',
        'rationale': 'High volatility expected. PSU bank with government backing.'
    },
    
    'BHARTIARTL.NS': {
        'name': 'Bharti Airtel Limited',
        'sector': 'Telecom',
        'current_price': 920.50,
        'change_pct': 2.85,
        'rsi': 68.7,
        'pe_ratio': 35.8,
        'roe': 0.08,
        'debt_to_equity': 1.25,
        'market_cap': 520000000000,
        'volume': 3800000,
        'risk_profile': 'High',
        'entry_price': 900.00,
        'suggested_amount': 15000,
        'stop_loss': 792.00,
        'holding_duration': '1-3 days',
        'rationale': 'High debt levels but strong market position. Telecom sector consolidation benefits.'
    },
    
    'KOTAKBANK.NS': {
        'name': 'Kotak Mahindra Bank Limited',
        'sector': 'Banking',
        'current_price': 1850.75,
        'change_pct': 1.45,
        'rsi': 59.2,
        'pe_ratio': 25.4,
        'roe': 0.16,
        'debt_to_equity': 0.78,
        'market_cap': 370000000000,
        'volume': 1800000,
        'risk_profile': 'Medium',
        'entry_price': 1820.00,
        'suggested_amount': 25000,
        'stop_loss': 1674.40,
        'holding_duration': '5-7 days',
        'rationale': 'Private sector bank with strong fundamentals. Good risk-reward ratio.'
    }
}

# Sample alert messages
SAMPLE_ALERTS = [
    {
        'symbol': 'HDFCBANK.NS',
        'type': 'rsi_overbought',
        'message': '🔔 ALERT: HDFCBANK.NS RSI is overbought (72.5). Consider taking profits.',
        'timestamp': '2024-01-15 10:30:00'
    },
    {
        'symbol': 'SBIN.NS',
        'type': 'price_drop',
        'message': '⚠️ ALERT: SBIN.NS has dropped 1.85%. Monitor closely.',
        'timestamp': '2024-01-15 09:45:00'
    },
    {
        'symbol': 'BHARTIARTL.NS',
        'type': 'stop_loss_breach',
        'message': '⚠️ ALERT: Sell BHARTIARTL.NS now. CMP ₹920.50 has dropped below stop-loss ₹900.00. Exit immediately.',
        'timestamp': '2024-01-15 11:15:00'
    }
]

# Sample portfolio metrics
SAMPLE_PORTFOLIO_METRICS = {
    'total_value': 125000,
    'total_investment': 100000,
    'total_return': 25.0,
    'avg_risk_score': 2.1,
    'diversification_score': 0.75,
    'sector_breakdown': {
        'Banking': 3,
        'Technology': 2,
        'FMCG': 2,
        'Oil & Gas': 1,
        'Telecom': 1
    }
}

# Sample weekly trading data
SAMPLE_WEEKLY_DATA = {
    'Monday': {
        'best_entry_time': '9:30-10:00 AM',
        'expected_exit': 'Same Day',
        'volatility': 'High',
        'reason': 'Week opening momentum'
    },
    'Tuesday': {
        'best_entry_time': '10:00-10:30 AM',
        'expected_exit': '2-3 Days',
        'volatility': 'Medium',
        'reason': 'Stable trading day'
    },
    'Wednesday': {
        'best_entry_time': '9:30-9:45 AM',
        'expected_exit': '1-2 Days',
        'volatility': 'Low',
        'reason': 'Mid-week consolidation'
    },
    'Thursday': {
        'best_entry_time': '10:30-11:00 AM',
        'expected_exit': '3-5 Days',
        'volatility': 'Medium',
        'reason': 'Pre-weekend positioning'
    },
    'Friday': {
        'best_entry_time': '9:15-9:30 AM',
        'expected_exit': 'Same Day',
        'volatility': 'High',
        'reason': 'Week closing volatility'
    }
}

# Sample screener URLs
SAMPLE_SCREENER_URLS = [
    'https://www.screener.in/screen/raw/?sort=market_cap&order=desc&source=',
    'https://www.screener.in/screen/raw/?sort=pe&order=asc&source=',
    'https://www.screener.in/screen/raw/?sort=roe&order=desc&source=',
    'https://www.screener.in/screen/raw/?sort=debt_to_equity&order=asc&source='
]

# Sample stock symbols for testing
SAMPLE_STOCK_SYMBOLS = [
    'RELIANCE.NS',
    'TCS.NS',
    'HDFCBANK.NS',
    'INFY.NS',
    'ICICIBANK.NS',
    'HINDUNILVR.NS',
    'ITC.NS',
    'SBIN.NS',
    'BHARTIARTL.NS',
    'KOTAKBANK.NS'
] 