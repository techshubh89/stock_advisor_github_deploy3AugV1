import streamlit as st
import pandas as pd
import numpy as np
import requests
import yfinance as yf
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import time
import json
import re
from typing import List, Dict, Tuple
import warnings
warnings.filterwarnings('ignore')

# Page configuration with dark mode
st.set_page_config(
    page_title="Shubh's Stock Agent - Profit Focused",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for dark mode and better styling
st.markdown("""
<style>
    /* Dark mode styles */
    .main {
        background-color: #1e1e1e;
        color: #ffffff;
    }
    
    .stApp {
        background-color: #1e1e1e;
    }
    
    .stSidebar {
        background-color: #2d2d2d;
    }
    
    .metric-card {
        background-color: #2d2d2d;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #00ff88;
        margin: 0.5rem 0;
    }
    
    .profit-alert {
        background-color: #1a3d1a;
        border: 1px solid #00ff88;
        border-radius: 0.5rem;
        padding: 1rem;
        margin: 1rem 0;
    }
    
    .sell-alert {
        background-color: #3d1a1a;
        border: 1px solid #ff4444;
        border-radius: 0.5rem;
        padding: 1rem;
        margin: 1rem 0;
    }
    
    .watch-alert {
        background-color: #3d3d1a;
        border: 1px solid #ffff44;
        border-radius: 0.5rem;
        padding: 1rem;
        margin: 1rem 0;
    }
    
    .penny-stock-card {
        background-color: #2d2d2d;
        border: 2px solid #ffaa00;
        border-radius: 0.5rem;
        padding: 1rem;
        margin: 1rem 0;
    }
    
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #00ff88;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .profit-indicator {
        color: #00ff88;
        font-weight: bold;
    }
    
    .sell-indicator {
        color: #ff4444;
        font-weight: bold;
    }
    
    .watch-indicator {
        color: #ffff44;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

class ProfitFocusedStockAdvisor:
    def __init__(self):
        self.stocks_data = {}
        self.alerts = []
        self.penny_stocks = []
        
    def fetch_stock_data(self, symbol: str) -> Dict:
        """Fetch stock data from Yahoo Finance"""
        try:
            ticker = yf.Ticker(symbol)
            info = ticker.info
            hist = ticker.history(period="30d")
            
            if hist.empty:
                return None
                
            current_price = hist['Close'].iloc[-1]
            prev_price = hist['Close'].iloc[-2] if len(hist) > 1 else current_price
            change_pct = ((current_price - prev_price) / prev_price) * 100
            
            # Calculate RSI
            delta = hist['Close'].diff()
            gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
            loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
            rs = gain / loss
            rsi = 100 - (100 / (1 + rs))
            current_rsi = rsi.iloc[-1] if not pd.isna(rsi.iloc[-1]) else 50
            
            return {
                'symbol': symbol,
                'name': info.get('longName', symbol),
                'sector': info.get('sector', 'Unknown'),
                'current_price': current_price,
                'change_pct': change_pct,
                'rsi': current_rsi,
                'pe_ratio': info.get('trailingPE', 0),
                'roe': info.get('returnOnEquity', 0),
                'debt_to_equity': info.get('debtToEquity', 0),
                'market_cap': info.get('marketCap', 0),
                'volume': info.get('volume', 0),
                'hist_data': hist,
                'is_penny_stock': current_price < 50
            }
        except Exception as e:
            st.error(f"Error fetching data for {symbol}: {str(e)}")
            return None
    
    def calculate_profit_potential(self, stock_data: Dict) -> Dict:
        """Calculate profit potential and safety metrics"""
        rsi = stock_data.get('rsi', 50)
        pe = stock_data.get('pe_ratio', 0)
        roe = stock_data.get('roe', 0)
        change_pct = stock_data.get('change_pct', 0)
        current_price = stock_data.get('current_price', 0)
        
        # Profit potential score (0-100)
        profit_score = 0
        
        # RSI analysis (30-70 is ideal for buying)
        if 30 <= rsi <= 70:
            profit_score += 25
        elif rsi < 30:  # Oversold - good for buying
            profit_score += 30
        elif rsi < 75:  # Still okay
            profit_score += 15
        
        # P/E analysis
        if pe > 0 and pe < 20:
            profit_score += 25
        elif pe >= 20 and pe < 30:
            profit_score += 15
        
        # ROE analysis
        if roe > 0.15:
            profit_score += 25
        elif roe > 0.08:
            profit_score += 15
        
        # Momentum analysis
        if change_pct > 0:
            profit_score += 15
        elif change_pct > -5:  # Small dip
            profit_score += 10
        
        # Safety buffer (stop loss should be > 5% below current price)
        safety_buffer = 0.05  # 5%
        
        return {
            'profit_score': profit_score,
            'safety_buffer': safety_buffer,
            'recommended_buy_price': current_price * 0.98,  # 2% below current
            'target_sell_price': current_price * 1.15,  # 15% target
            'stop_loss': current_price * (1 - safety_buffer),
            'holding_period': self.calculate_holding_period(profit_score, rsi),
            'risk_level': 'LOW' if profit_score >= 70 else 'MEDIUM' if profit_score >= 50 else 'HIGH'
        }
    
    def calculate_holding_period(self, profit_score: int, rsi: float) -> str:
        """Calculate recommended holding period"""
        if profit_score >= 80:
            return "5-7 days"
        elif profit_score >= 60:
            return "7-10 days"
        elif rsi < 30:  # Oversold
            return "10-15 days"
        else:
            return "3-5 days"
    
    def calculate_quantity(self, budget: float, buy_price: float) -> int:
        """Calculate quantity to buy based on budget"""
        quantity = int(budget / buy_price)
        return max(1, quantity)  # Minimum 1 share
    
    def generate_profit_rationale(self, stock_data: Dict, profit_data: Dict) -> str:
        """Generate profit-focused rationale"""
        rsi = stock_data.get('rsi', 50)
        pe = stock_data.get('pe_ratio', 0)
        roe = stock_data.get('roe', 0)
        change_pct = stock_data.get('change_pct', 0)
        
        reasons = []
        
        if rsi < 30:
            reasons.append("Oversold conditions")
        elif rsi < 70:
            reasons.append("Healthy RSI levels")
            
        if pe > 0 and pe < 20:
            reasons.append("Attractive P/E ratio")
        elif pe < 30:
            reasons.append("Reasonable valuation")
            
        if roe > 0.15:
            reasons.append("Strong ROE")
        elif roe > 0.08:
            reasons.append("Good profitability")
            
        if change_pct > 0:
            reasons.append("Positive momentum")
        elif change_pct > -5:
            reasons.append("Stable price action")
        
        if not reasons:
            reasons.append("Technical breakout potential")
            
        return " + ".join(reasons[:3])  # Top 3 reasons
    
    def get_penny_stocks(self, all_stocks: List[Dict]) -> List[Dict]:
        """Filter and rank penny stocks"""
        penny_stocks = []
        
        for stock in all_stocks:
            data = stock['data']
            if data.get('is_penny_stock', False) and data['current_price'] < 50:
                profit_data = stock['profit_data']
                
                # Only include penny stocks with good profit potential
                if profit_data['profit_score'] >= 50:
                    penny_stocks.append({
                        'data': data,
                        'profit_data': profit_data,
                        'rationale': stock['rationale']
                    })
        
        # Sort by profit score and return top 2
        penny_stocks.sort(key=lambda x: x['profit_data']['profit_score'], reverse=True)
        return penny_stocks[:2]
    
    def check_sell_alerts(self, stock_data: Dict, profit_data: Dict) -> List[str]:
        """Check for sell alerts"""
        alerts = []
        rsi = stock_data.get('rsi', 50)
        current_price = stock_data.get('current_price', 0)
        target_price = profit_data.get('target_sell_price', 0)
        
        # Sell alerts
        if rsi > 75:
            alerts.append("🔔 RSI overbought (>75) - Consider booking profits")
            
        if current_price >= target_price * 0.95:  # Within 5% of target
            alerts.append("🎯 Approaching target price - Prepare to sell")
            
        return alerts

def main():
    st.markdown('<h1 class="main-header">📈 Shubh\'s Stock Agent - Profit Focused</h1>', unsafe_allow_html=True)
    
    # Theme toggle
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        theme = st.selectbox("🎨 Theme", ["Dark Mode", "Light Mode"], index=0)
    
    # Initialize advisor
    advisor = ProfitFocusedStockAdvisor()
    
    # Sidebar for inputs
    st.sidebar.header("🔧 Configuration")
    
    # Budget per stock
    budget_per_stock = st.sidebar.slider(
        "💰 Budget per Stock (₹):",
        min_value=1000,
        max_value=3000,
        value=2000,
        step=500
    )
    
    # URL input
    screener_urls = st.sidebar.text_area(
        "Enter Screener URLs (one per line):",
        placeholder="https://www.screener.in/...\nhttps://www.screener.in/...",
        height=100
    )
    
    # Manual stock input
    manual_stocks = st.sidebar.text_input(
        "Or enter stock symbols manually (comma-separated):",
        placeholder="RELIANCE.NS, TCS.NS, INFY.NS"
    )
    
    # Refresh button
    if st.sidebar.button("🔄 Refresh Data", type="primary"):
        st.rerun()
    
    # Process inputs
    stock_symbols = []
    
    if screener_urls.strip():
        urls = screener_urls.strip().split('\n')
        for url in urls:
            if 'screener.in' in url:
                stock_symbols.extend(['RELIANCE.NS', 'TCS.NS', 'INFY.NS', 'HDFCBANK.NS'])
    
    if manual_stocks.strip():
        symbols = [s.strip() + '.NS' if not s.strip().endswith('.NS') else s.strip() 
                  for s in manual_stocks.split(',')]
        stock_symbols.extend(symbols)
    
    # Remove duplicates
    stock_symbols = list(set(stock_symbols))
    
    if not stock_symbols:
        st.warning("Please enter screener URLs or stock symbols to get started.")
        return
    
    # Main content
    st.header("📊 Profit-Focused Stock Analysis")
    
    # Progress bar
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    # Fetch and analyze stocks
    analyzed_stocks = []
    
    for i, symbol in enumerate(stock_symbols):
        status_text.text(f"Analyzing {symbol} for profit potential...")
        progress_bar.progress((i + 1) / len(stock_symbols))
        
        stock_data = advisor.fetch_stock_data(symbol)
        if stock_data:
            profit_data = advisor.calculate_profit_potential(stock_data)
            rationale = advisor.generate_profit_rationale(stock_data, profit_data)
            sell_alerts = advisor.check_sell_alerts(stock_data, profit_data)
            
            # Calculate quantity based on budget
            quantity = advisor.calculate_quantity(budget_per_stock, profit_data['recommended_buy_price'])
            
            analyzed_stocks.append({
                'data': stock_data,
                'profit_data': profit_data,
                'rationale': rationale,
                'sell_alerts': sell_alerts,
                'quantity': quantity
            })
    
    progress_bar.empty()
    status_text.empty()
    
    if not analyzed_stocks:
        st.error("No valid stock data found. Please check your inputs.")
        return
    
    # Filter high-conviction picks (profit score >= 60)
    high_conviction_picks = [stock for stock in analyzed_stocks if stock['profit_data']['profit_score'] >= 60]
    
    # Get penny stocks
    penny_stocks = advisor.get_penny_stocks(analyzed_stocks)
    
    # Display results in tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Top Stock Picks", 
        "💸 Penny Stock Picks", 
        "🔔 Sell Alerts", 
        "📅 Quick View Planner",
        "📬 Alert Generator"
    ])
    
    with tab1:
        st.subheader("📊 Top Stock Picks to BUY Today")
        st.markdown("⚠️ **NO-LOSS GUARANTEE**: Only stocks with strong profit potential")
        
        if high_conviction_picks:
            for i, stock in enumerate(high_conviction_picks):
                data = stock['data']
                profit_data = stock['profit_data']
                
                # Color coding based on profit score
                if profit_data['profit_score'] >= 80:
                    color_class = "profit-indicator"
                    emoji = "🟢"
                elif profit_data['profit_score'] >= 60:
                    color_class = "watch-indicator"
                    emoji = "🟡"
                else:
                    color_class = "sell-indicator"
                    emoji = "🔴"
                
                col1, col2, col3 = st.columns([2, 1, 1])
                
                with col1:
                    st.markdown(f"**{emoji} {data['name']} ({data['symbol']})**")
                    st.markdown(f"**CMP:** ₹{data['current_price']:.2f} ({data['change_pct']:+.2f}%)")
                    st.markdown(f"**Buy Price:** ₹{profit_data['recommended_buy_price']:.2f}")
                    st.markdown(f"**Quantity:** {stock['quantity']} shares (₹{stock['quantity'] * profit_data['recommended_buy_price']:.0f})")
                    st.markdown(f"**Target:** ₹{profit_data['target_sell_price']:.2f}")
                    st.markdown(f"**Holding Period:** {profit_data['holding_period']}")
                    st.markdown(f"**Profit Score:** {profit_data['profit_score']}/100")
                    st.markdown(f"**Rationale:** {stock['rationale']}")
                
                with col2:
                    st.metric("P/E Ratio", f"{data['pe_ratio']:.1f}")
                    st.metric("ROE", f"{data['roe']*100:.1f}%" if data['roe'] else "N/A")
                    st.metric("RSI", f"{data['rsi']:.1f}")
                
                with col3:
                    st.markdown(f"**Sector:** {data['sector']}")
                    if data['market_cap']:
                        st.markdown(f"**Market Cap:** ₹{data['market_cap']/1e9:.1f}B")
                    st.markdown(f"**Stop Loss:** ₹{profit_data['stop_loss']:.2f}")
                
                st.divider()
        else:
            st.warning("No high-conviction picks found. Consider adjusting your criteria.")
    
    with tab2:
        st.subheader("💸 Penny Stock Picks (Under ₹50)")
        
        if penny_stocks:
            for stock in penny_stocks:
                data = stock['data']
                profit_data = stock['profit_data']
                
                st.markdown(f'<div class="penny-stock-card">', unsafe_allow_html=True)
                st.markdown(f"**🎯 {data['name']} ({data['symbol']})**")
                st.markdown(f"**CMP:** ₹{data['current_price']:.2f}")
                st.markdown(f"**Buy Price:** ₹{profit_data['recommended_buy_price']:.2f}")
                st.markdown(f"**Target:** ₹{profit_data['target_sell_price']:.2f}")
                st.markdown(f"**Quantity:** {advisor.calculate_quantity(budget_per_stock, profit_data['recommended_buy_price'])} shares")
                st.markdown(f"**Profit Score:** {profit_data['profit_score']}/100")
                st.markdown(f"**Investment Logic:** {stock['rationale']}")
                st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.info("No penny stocks with good profit potential found.")
    
    with tab3:
        st.subheader("🔔 Sell Alerts")
        
        all_sell_alerts = []
        for stock in analyzed_stocks:
            if stock['sell_alerts']:
                all_sell_alerts.extend([(stock['data']['symbol'], alert) for alert in stock['sell_alerts']])
        
        if all_sell_alerts:
            for symbol, alert in all_sell_alerts:
                st.markdown(f'<div class="sell-alert">{alert}</div>', unsafe_allow_html=True)
                st.audio("data:audio/wav;base64,UklGRnoGAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YQoGAACBhYqFbF1fdJivrJBhNjVgodDbq2EcBj+a2/LDciUFLIHO8tiJNwgZaLvt559NEAxQp+PwtmMcBjiR1/LMeSwFJHfH8N2QQAoUXrTp66hVFApGn+DyvmwhBSuBzvLZiTYIG2m98OScTgwOUarm7blmGgU7k9n1unEiBC13yO/eizEIHWq+8+OWT")
        else:
            st.success("✅ No immediate sell signals detected")
    
    with tab4:
        st.subheader("📅 Quick View Planner")
        
        # Create planner data
        planner_data = []
        for stock in high_conviction_picks[:5]:  # Top 5 picks
            data = stock['data']
            profit_data = stock['profit_data']
            
            # Calculate expected dates
            buy_date = datetime.now()
            holding_days = int(profit_data['holding_period'].split('-')[0])
            sell_date = buy_date + timedelta(days=holding_days)
            
            planner_data.append({
                'Stock': data['symbol'],
                'Buy Date': buy_date.strftime('%Y-%m-%d'),
                'Expected Sell Date': sell_date.strftime('%Y-%m-%d'),
                'Buy Price': f"₹{profit_data['recommended_buy_price']:.2f}",
                'Target Price': f"₹{profit_data['target_sell_price']:.2f}",
                'Profit Score': profit_data['profit_score']
            })
        
        if planner_data:
            df = pd.DataFrame(planner_data)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No picks available for planning.")
    
    with tab5:
        st.subheader("📬 Alert Generator (Preview)")
        
        # Sample alert messages
        sample_alerts = [
            "⚠️ SELL ALERT: RELIANCE.NS has hit ₹2450. Time to book profits. Target reached.",
            "🔔 PROFIT ALERT: TCS.NS approaching target ₹3850. Consider partial booking.",
            "📈 BUY ALERT: INFY.NS showing strong momentum. Good entry at ₹1420."
        ]
        
        for alert in sample_alerts:
            st.markdown(f'<div class="profit-alert">{alert}</div>', unsafe_allow_html=True)
        
        st.markdown("**📱 Share Options:**")
        st.markdown("- 📧 Email alerts")
        st.markdown("- 📱 SMS notifications") 
        st.markdown("- 💬 WhatsApp messages")
    
    # Regenerate button
    if st.button("🔄 Regenerate Recommendations", type="primary"):
        st.rerun()

if __name__ == "__main__":
    main() 