import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
import re
from datetime import datetime, timedelta

def extract_stock_symbols_from_url(url: str) -> List[str]:
    """
    Extract stock symbols from screener URLs
    This is a simplified implementation - in practice, you'd need to parse the actual screener data
    """
    # Common patterns for stock symbols in URLs
    patterns = [
        r'stock=([A-Z]+)',
        r'symbol=([A-Z]+)',
        r'([A-Z]{2,10})\.NS',
        r'([A-Z]{2,10})\.BO'
    ]
    
    symbols = []
    for pattern in patterns:
        matches = re.findall(pattern, url.upper())
        symbols.extend(matches)
    
    # Add .NS suffix if not present
    symbols = [f"{symbol}.NS" if not symbol.endswith(('.NS', '.BO')) else symbol 
              for symbol in symbols]
    
    return list(set(symbols))

def calculate_rsi(prices: pd.Series, period: int = 14) -> pd.Series:
    """Calculate RSI (Relative Strength Index)"""
    delta = prices.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    return rsi

def calculate_moving_averages(prices: pd.Series, periods: List[int]) -> Dict[int, pd.Series]:
    """Calculate multiple moving averages"""
    return {period: prices.rolling(window=period).mean() for period in periods}

def calculate_volatility(prices: pd.Series, period: int = 20) -> float:
    """Calculate price volatility"""
    returns = prices.pct_change().dropna()
    return returns.rolling(window=period).std().iloc[-1] * np.sqrt(252)

def calculate_support_resistance(hist_data: pd.DataFrame) -> Tuple[float, float]:
    """Calculate support and resistance levels"""
    high = hist_data['High'].max()
    low = hist_data['Low'].min()
    close = hist_data['Close'].iloc[-1]
    
    # Simple support/resistance calculation
    resistance = high * 1.02  # 2% above recent high
    support = low * 0.98      # 2% below recent low
    
    return support, resistance

def format_currency(amount: float) -> str:
    """Format currency amounts with proper Indian notation"""
    if amount >= 1e7:  # 1 crore
        return f"₹{amount/1e7:.2f}Cr"
    elif amount >= 1e5:  # 1 lakh
        return f"₹{amount/1e5:.2f}L"
    elif amount >= 1e3:  # 1 thousand
        return f"₹{amount/1e3:.1f}K"
    else:
        return f"₹{amount:.2f}"

def format_percentage(value: float) -> str:
    """Format percentage values"""
    return f"{value:+.2f}%" if value != 0 else "0.00%"

def get_risk_color(risk_profile: str) -> str:
    """Get color for risk profile"""
    colors = {
        'Low': '#4CAF50',    # Green
        'Medium': '#FF9800',  # Orange
        'High': '#F44336'     # Red
    }
    return colors.get(risk_profile, '#9E9E9E')

def get_metric_emoji(value: float, metric_type: str) -> str:
    """Get emoji based on metric value"""
    if metric_type == 'pe_ratio':
        if value < 15:
            return "🟢"
        elif value < 25:
            return "🟡"
        else:
            return "🔴"
    elif metric_type == 'roe':
        if value > 0.15:
            return "🟢"
        elif value > 0.08:
            return "🟡"
        else:
            return "🔴"
    elif metric_type == 'debt_equity':
        if value < 0.5:
            return "🟢"
        elif value < 1.0:
            return "🟡"
        else:
            return "🔴"
    elif metric_type == 'rsi':
        if 30 <= value <= 70:
            return "🟢"
        elif 20 <= value <= 80:
            return "🟡"
        else:
            return "🔴"
    else:
        return "⚪"

def generate_alert_message(stock_symbol: str, alert_type: str, current_price: float, 
                         threshold_price: float = None) -> str:
    """Generate formatted alert messages"""
    if alert_type == 'stop_loss_breach':
        return f"⚠️ ALERT: Sell {stock_symbol} now. CMP ₹{current_price:.2f} has dropped below stop-loss ₹{threshold_price:.2f}. Exit immediately."
    elif alert_type == 'price_drop':
        return f"⚠️ ALERT: {stock_symbol} has dropped significantly. Current price: ₹{current_price:.2f}. Monitor closely."
    elif alert_type == 'rsi_overbought':
        return f"🔔 ALERT: {stock_symbol} RSI is overbought. Consider taking profits."
    elif alert_type == 'trend_reversal':
        return f"⚠️ ALERT: {stock_symbol} showing trend reversal signs. Review position."
    else:
        return f"⚠️ ALERT: {stock_symbol} - {alert_type}"

def calculate_optimal_entry_time(volatility: float) -> str:
    """Calculate optimal entry time based on volatility"""
    if volatility > 0.4:
        return "9:15-9:30 AM"  # High volatility - early entry
    elif volatility > 0.25:
        return "9:30-10:00 AM"  # Medium volatility
    else:
        return "10:00-10:30 AM"  # Low volatility - wait for stability

def calculate_position_size(capital: float, risk_profile: str, stock_price: float) -> float:
    """Calculate position size based on risk profile and capital"""
    risk_multipliers = {
        'Low': 0.1,      # 10% of capital per stock
        'Medium': 0.08,   # 8% of capital per stock
        'High': 0.05      # 5% of capital per stock
    }
    
    max_position = capital * risk_multipliers.get(risk_profile, 0.08)
    shares = max_position / stock_price
    return shares

def validate_stock_symbol(symbol: str) -> bool:
    """Validate stock symbol format"""
    # Basic validation for Indian stock symbols
    pattern = r'^[A-Z]{2,10}\.(NS|BO)$'
    return bool(re.match(pattern, symbol.upper()))

def clean_stock_symbol(symbol: str) -> str:
    """Clean and standardize stock symbol"""
    symbol = symbol.strip().upper()
    if not symbol.endswith(('.NS', '.BO')):
        symbol += '.NS'
    return symbol

def calculate_portfolio_metrics(stocks_data: List[Dict]) -> Dict:
    """Calculate portfolio-level metrics"""
    if not stocks_data:
        return {}
    
    total_value = sum(stock['data']['current_price'] * stock.get('shares', 1) 
                     for stock in stocks_data)
    total_investment = sum(stock.get('suggested_amount', 0) for stock in stocks_data)
    
    # Calculate portfolio risk score
    risk_scores = {'Low': 1, 'Medium': 2, 'High': 3}
    avg_risk_score = np.mean([risk_scores[stock['risk_profile']] for stock in stocks_data])
    
    # Calculate sector diversification
    sectors = [stock['data']['sector'] for stock in stocks_data]
    sector_counts = pd.Series(sectors).value_counts()
    diversification_score = 1 - (sector_counts.max() / len(sectors))
    
    return {
        'total_value': total_value,
        'total_investment': total_investment,
        'avg_risk_score': avg_risk_score,
        'diversification_score': diversification_score,
        'sector_breakdown': sector_counts.to_dict()
    }

def get_weekly_trading_insights() -> Dict:
    """Get insights for weekly trading patterns"""
    today = datetime.now()
    day_name = today.strftime('%A')
    
    insights = {
        'Monday': {
            'mood': 'Optimistic',
            'strategy': 'Look for momentum plays',
            'caution': 'High volatility expected'
        },
        'Tuesday': {
            'mood': 'Stable',
            'strategy': 'Good for swing trades',
            'caution': 'Monitor global cues'
        },
        'Wednesday': {
            'mood': 'Consolidation',
            'strategy': 'Focus on quality stocks',
            'caution': 'Low volume expected'
        },
        'Thursday': {
            'mood': 'Cautious',
            'strategy': 'Reduce positions',
            'caution': 'Weekend profit booking'
        },
        'Friday': {
            'mood': 'Volatile',
            'strategy': 'Day trading only',
            'caution': 'High volatility expected'
        }
    }
    
    return insights.get(day_name, {
        'mood': 'Neutral',
        'strategy': 'Standard approach',
        'caution': 'Monitor market conditions'
    })

def format_time_duration(days: int) -> str:
    """Format time duration in a readable format"""
    if days == 1:
        return "1 day"
    elif days < 7:
        return f"{days} days"
    elif days < 30:
        weeks = days // 7
        remaining_days = days % 7
        if remaining_days == 0:
            return f"{weeks} week{'s' if weeks > 1 else ''}"
        else:
            return f"{weeks} week{'s' if weeks > 1 else ''} {remaining_days} day{'s' if remaining_days > 1 else ''}"
    else:
        months = days // 30
        remaining_days = days % 30
        if remaining_days == 0:
            return f"{months} month{'s' if months > 1 else ''}"
        else:
            return f"{months} month{'s' if months > 1 else ''} {remaining_days} day{'s' if remaining_days > 1 else ''}" 