# Configuration file for Shubh's Stock Agent - Profit Focused

# Profit-Focused Parameters
PROFIT_PARAMETERS = {
    'BUDGET_RANGE': {
        'min_budget': 1000,  # ₹1,000 minimum
        'max_budget': 3000,  # ₹3,000 maximum
        'default_budget': 2000  # ₹2,000 default
    },
    'PROFIT_SCORING': {
        'rsi_weight': 0.25,
        'pe_weight': 0.25,
        'roe_weight': 0.25,
        'momentum_weight': 0.15,
        'volume_weight': 0.10
    },
    'TARGET_SETTINGS': {
        'profit_target_pct': 15,  # 15% profit target
        'safety_buffer_pct': 5,   # 5% safety buffer
        'buy_discount_pct': 2     # 2% below current price
    }
}

# Penny Stock Parameters
PENNY_STOCK_PARAMETERS = {
    'max_price': 50,  # Maximum price for penny stocks
    'min_profit_score': 50,  # Minimum profit score for penny stocks
    'max_penny_stocks': 2,  # Maximum penny stocks to recommend
    'penny_stock_bonus': 10  # Bonus points for penny stocks
}

# Technical Analysis Parameters
TECHNICAL_PARAMETERS = {
    'rsi_period': 14,
    'rsi_oversold': 30,
    'rsi_overbought': 75,
    'rsi_ideal_min': 30,
    'rsi_ideal_max': 70,
    'sma_short': 20,
    'sma_long': 50,
    'volume_ma': 20
}

# Fundamental Analysis Parameters
FUNDAMENTAL_PARAMETERS = {
    'excellent_pe_ratio': 15,  # Excellent P/E ratio threshold
    'good_pe_ratio': 20,       # Good P/E ratio threshold
    'max_pe_ratio': 30,        # Maximum acceptable P/E
    'excellent_roe': 0.20,     # Excellent ROE threshold (20%)
    'good_roe': 0.15,          # Good ROE threshold (15%)
    'min_roe': 0.08            # Minimum acceptable ROE
}

# Holding Period Parameters
HOLDING_PERIOD_PARAMETERS = {
    'high_conviction_days': '5-7',    # 80+ profit score
    'medium_conviction_days': '7-10', # 60-79 profit score
    'oversold_days': '10-15',         # RSI < 30
    'default_days': '3-5'             # Default holding period
}

# Alert Parameters
ALERT_PARAMETERS = {
    'rsi_overbought_threshold': 75,
    'target_approach_threshold': 0.95,  # 95% of target price
    'profit_booking_threshold': 0.90,   # 90% of target price
    'volume_spike_threshold': 2.0
}

# UI Parameters
UI_PARAMETERS = {
    'page_title': "Shubh's Stock Agent - Profit Focused",
    'page_icon': "📈",
    'layout': "wide",
    'initial_sidebar_state': "expanded",
    'default_theme': "dark"
}

# Color Schemes for Dark Mode
COLORS = {
    'profit_green': '#00ff88',
    'sell_red': '#ff4444',
    'watch_yellow': '#ffff44',
    'penny_orange': '#ffaa00',
    'dark_bg': '#1e1e1e',
    'dark_card': '#2d2d2d',
    'dark_sidebar': '#2d2d2d'
}

# Sample Stock Symbols for Testing
SAMPLE_STOCKS = [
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

# Penny Stock Examples (for testing)
PENNY_STOCK_EXAMPLES = [
    'SUZLON.NS',  # Suzlon Energy
    'JPASSOCIAT.NS',  # Jaiprakash Associates
    'UNIONBANK.NS',  # Union Bank of India
    'IDBI.NS',  # IDBI Bank
    'PNB.NS'  # Punjab National Bank
]

# Sector Information
SECTORS = {
    'Technology': ['TCS.NS', 'INFY.NS', 'WIPRO.NS'],
    'Banking': ['HDFCBANK.NS', 'ICICIBANK.NS', 'SBIN.NS', 'KOTAKBANK.NS'],
    'Oil & Gas': ['RELIANCE.NS', 'ONGC.NS'],
    'FMCG': ['HINDUNILVR.NS', 'ITC.NS'],
    'Telecom': ['BHARTIARTL.NS'],
    'Automobile': ['MARUTI.NS', 'TATAMOTORS.NS'],
    'Pharmaceuticals': ['SUNPHARMA.NS', 'DRREDDY.NS']
}

# Profit Scoring Weights
PROFIT_WEIGHTS = {
    'rsi_weight': 0.25,
    'pe_weight': 0.25,
    'roe_weight': 0.25,
    'momentum_weight': 0.15,
    'volume_weight': 0.10
}

# Alert Message Templates
ALERT_TEMPLATES = {
    'sell_alert': "⚠️ SELL ALERT: {symbol} has hit ₹{price}. Time to book profits. Target reached.",
    'profit_alert': "🔔 PROFIT ALERT: {symbol} approaching target ₹{price}. Consider partial booking.",
    'buy_alert': "📈 BUY ALERT: {symbol} showing strong momentum. Good entry at ₹{price}.",
    'penny_alert': "💸 PENNY STOCK: {symbol} at ₹{price} showing turnaround potential."
}

# Email/SMS/WhatsApp Templates
MESSAGE_TEMPLATES = {
    'email_subject': "🚨 Stock Alert: {symbol} - {action}",
    'email_body': """
    Dear Investor,
    
    {alert_message}
    
    Current Price: ₹{current_price}
    Target Price: ₹{target_price}
    Recommended Action: {action}
    
    Best regards,
    Shubh's Stock Agent
    """,
    'sms_body': "🚨 {symbol}: {action} at ₹{price}. Target: ₹{target}",
    'whatsapp_body': """
    📈 *Stock Alert*
    
    *{symbol}*: {action}
    Current: ₹{current_price}
    Target: ₹{target_price}
    
    _Shubh's Stock Agent_
    """
} 