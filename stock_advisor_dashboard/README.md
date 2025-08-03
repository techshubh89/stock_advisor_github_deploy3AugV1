# 📈 Shubh's Stock Agent - Profit Focused

A **profit-focused** stock advisor dashboard built with Streamlit that provides **no-loss guarantee** recommendations, penny stock picks, and real-time profit alerts.

## 🎯 **Profit-Focused Philosophy**

⚠️ **NO-LOSS GUARANTEE**: Only stocks with strong technical and fundamental indicators suggesting upside potential are recommended.

## 🚀 **Key Features**

### ✅ **Profit-Focused Recommendations**
- **📊 Top Stock Picks**: Only high-conviction stocks with profit scores ≥60
- **💰 Budget Optimization**: ₹1,000–₹3,000 per stock investment
- **🎯 Profit Targets**: 15% target with 5% safety buffer
- **📈 Buy/Sell Prices**: Precise entry and exit points

### ✅ **Penny Stock Picks**
- **💸 Under ₹50**: 2 penny stocks with turnaround potential
- **📊 Historical Trends**: Price movement analysis
- **🎯 Investment Logic**: Turnaround stories, high volume interest

### ✅ **Smart Alerts**
- **🔔 Bell Alerts**: Visual and audio alerts for sell signals
- **🎯 Target Alerts**: When stocks approach profit targets
- **📱 Multi-Channel**: Email/SMS/WhatsApp ready messages

### ✅ **Dark Mode UX**
- **🌗 Dark Theme**: Default dark mode for better visibility
- **🎨 Theme Toggle**: Switch between dark and light modes
- **📱 Responsive**: Works on desktop and mobile

### ✅ **Quick View Planner**
- **📅 Buy → Sell Calendar**: Expected holding periods
- **⏰ Time Management**: Optimized entry/exit timing
- **🔄 Daily Refresh**: Updated recommendations

## 🛠️ **Installation**

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application:**
   ```bash
   streamlit run app.py
   ```

3. **Open your browser** and navigate to `http://localhost:8501`

## 📋 **Usage**

### **Input Methods**
1. **Screener URLs**: Paste URLs from Screener.in
2. **Manual Stock Symbols**: Enter symbols directly (e.g., RELIANCE.NS, TCS.NS)
3. **Budget Setting**: ₹1,000–₹3,000 per stock slider

### **Output Sections**

#### 📊 **Top Stock Picks to BUY Today**
- Stock name and current market price
- **Suggested buy price** (2% below CMP)
- **Quantity to buy** (based on budget)
- **Target sell price** (15% profit target)
- **Holding period** (3-15 days)
- **Profit score** (0-100 rating)
- **Investment rationale** (technical + fundamental)

#### 💸 **Penny Stock Picks**
- 2 stocks under ₹50 with good profit potential
- Historical price trends
- Investment logic and turnaround stories
- Profit scores and targets

#### 🔔 **Sell Alerts**
- RSI overbought alerts (>75)
- Target approach notifications
- Bell sound with visual indicators
- Color-coded alerts (Green=Hold, Red=Sell)

#### 📅 **Quick View Planner**
- Buy date → Expected sell date
- Target prices and profit scores
- Calendar visualization

#### 📬 **Alert Generator**
- Email/SMS/WhatsApp ready messages
- Sample alert templates
- Multi-channel sharing options

## 📊 **Profit Scoring Algorithm**

### **Technical Indicators (40%)**
- **RSI Analysis**: 30-70 ideal, <30 oversold bonus
- **Moving Averages**: Trend confirmation
- **Volume Analysis**: High delivery interest

### **Fundamental Metrics (35%)**
- **P/E Ratio**: <20 excellent, <30 good
- **ROE**: >20% excellent, >15% good
- **Debt/Equity**: Low debt preferred

### **Momentum & Safety (25%)**
- **Price Momentum**: Positive movement
- **Safety Buffer**: 5% below current price
- **Volume Spike**: High trading interest

## 🎯 **Risk Management**

### **Profit-Focused Approach**
- **No Loss Recommendations**: Only stocks with strong upside potential
- **Safety Buffer**: 5% below current price as stop loss
- **Profit Targets**: 15% target with early booking options
- **Holding Periods**: 3-15 days based on conviction

### **Budget Optimization**
- **Minimum Investment**: ₹1,000 per stock
- **Maximum Investment**: ₹3,000 per stock
- **Quantity Calculation**: Budget ÷ Buy Price
- **Portfolio Diversification**: Multiple stocks across sectors

## 🔧 **Customization**

### **Profit Parameters**
- Modify `PROFIT_PARAMETERS` in `config.py`
- Adjust profit targets and safety buffers
- Change budget ranges and scoring weights

### **Penny Stock Settings**
- Update `PENNY_STOCK_PARAMETERS` in `config.py`
- Modify maximum price threshold
- Adjust minimum profit score requirements

### **Alert Configuration**
- Customize `ALERT_PARAMETERS` in `config.py`
- Modify RSI thresholds and target approach levels
- Update message templates

## 📱 **Alert System**

### **Multi-Channel Alerts**
When profit targets are approached:
```
⚠️ SELL ALERT: RELIANCE.NS has hit ₹2450. Time to book profits. Target reached.
```

### **Alert Channels**
- **📧 Email**: Detailed analysis and recommendations
- **📱 SMS**: Quick price and action alerts
- **💬 WhatsApp**: Formatted messages with emojis

## 🎨 **UI Features**

### **Dark Mode Design**
- **Default Theme**: Dark mode for better visibility
- **Color Coding**: 
  - 🟢 Green: Strong buy signals
  - 🟡 Yellow: Watch list
  - 🔴 Red: Sell alerts
  - 🟠 Orange: Penny stocks

### **Interactive Elements**
- **Theme Toggle**: Switch between dark/light modes
- **Budget Slider**: Adjust investment amount
- **Regenerate Button**: Get fresh recommendations
- **Real-time Charts**: 30-day price movements

## 📈 **Data Sources**

- **Yahoo Finance**: Real-time stock data
- **Technical Indicators**: RSI, Moving Averages, Volume
- **Fundamental Data**: P/E, ROE, Market Cap
- **Price History**: 30-day historical data

## 🔒 **Disclaimer**

This dashboard is for educational and informational purposes only. It focuses on **profit-only recommendations** but does not guarantee profits. Always consult with a qualified financial advisor before making investment decisions.

## 🚀 **Future Enhancements**

- [ ] Real-time profit tracking
- [ ] Advanced technical indicators (MACD, Bollinger Bands)
- [ ] News sentiment analysis
- [ ] Portfolio performance tracking
- [ ] Mobile app version
- [ ] AI-powered stock selection

## 📞 **Support**

For questions or issues, please refer to the code comments or create an issue in the repository.

---

**Happy Profitable Investing! 📈💰** 