# AI Stock Prediction System with News Sentiment Analysis

## Project Demo

🎥 Video Walkthrough:
https://www.loom.com/share/209bbdf4ab214fe19685da55635bebbd

---

## Overview

This project is an AI-powered stock analysis platform that combines Machine Learning and News Sentiment Analysis to support investment decision-making.

The system analyzes historical stock data, evaluates market sentiment from recent news headlines, and generates intelligent BUY, SELL, HOLD, STRONG BUY, or STRONG SELL recommendations through an interactive dashboard.

The objective of this project is to provide investors with a single platform that combines technical analysis and market sentiment, helping them make more informed investment decisions.

---

# Problem Statement

Retail investors often rely on multiple platforms to analyze stock trends and market news. This fragmented approach makes decision-making difficult, time-consuming, and prone to human bias.

### Key Challenges

* Analyzing historical stock performance
* Understanding market sentiment from financial news
* Managing information overload
* Lack of technical expertise
* Making objective investment decisions

As a result, investors may miss opportunities or make decisions based on incomplete information.

---

# Solution Approach

The application combines Machine Learning and Natural Language Processing to provide a unified stock analysis experience.

### Core Components

* Historical Stock Price Analysis
* Machine Learning-Based Price Prediction
* News Sentiment Analysis
* Recommendation Engine
* Interactive Data Visualization
* AI-Based Summary Generation

The system evaluates both historical market behavior and current news sentiment before generating a final recommendation.

---

# Architecture

```text
┌───────────────────────────┐
│           User            │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│    Streamlit Dashboard    │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│     Yahoo Finance API     │
└─────────────┬─────────────┘
              │
     ┌────────┴────────┐
     │                 │
     ▼                 ▼

┌────────────────┐   ┌────────────────┐
│ Historical     │   │ Latest News    │
│ Stock Data     │   │ Headlines      │
└───────┬────────┘   └───────┬────────┘
        │                    │
        ▼                    ▼

┌────────────────┐   ┌────────────────┐
│ Feature        │   │ Sentiment      │
│ Engineering    │   │ Analysis       │
│ (Lag Features) │   │ (TextBlob)     │
└───────┬────────┘   └───────┬────────┘
        │                    │
        ▼                    ▼

┌────────────────┐   ┌────────────────┐
│ Random Forest  │   │ Sentiment      │
│ ML Model       │   │ Score          │
└───────┬────────┘   └───────┬────────┘
        │                    │
        └────────┬───────────┘
                 │
                 ▼

      ┌───────────────────────┐
      │ Recommendation Engine │
      └───────────┬───────────┘
                  │
                  ▼

      ┌───────────────────────┐
      │ BUY / SELL / HOLD     │
      │ STRONG BUY / SELL     │
      └───────────┬───────────┘
                  │
                  ▼

      ┌───────────────────────┐
      │ Visualization & AI    │
      │ Summary Dashboard     │
      └───────────────────────┘
```

---

# Technology Stack

| Category             | Technology                            |
| -------------------- | ------------------------------------- |
| Programming Language | Python                                |
| Framework            | Streamlit                             |
| Machine Learning     | Scikit-Learn, Random Forest Regressor |
| Data Processing      | Pandas, NumPy                         |
| Sentiment Analysis   | TextBlob                              |
| Data Visualization   | Plotly                                |
| Data Source          | Yahoo Finance API (yfinance)          |

---

# Key Features

### Historical Stock Analysis

Analyze stock price movement over different time periods.

### Machine Learning Prediction

Predict future stock price trends using Random Forest Regression.

### News Sentiment Analysis

Analyze recent financial news headlines to determine market sentiment.

### Recommendation Engine

Generate BUY, SELL, HOLD, STRONG BUY, and STRONG SELL recommendations.

### Interactive Dashboard

Provide charts, metrics, and AI-generated insights in a user-friendly interface.

### AI Summary

Generate a concise explanation of market conditions and prediction results.

---

# Key Learnings

* Machine Learning Model Development
* Feature Engineering Techniques
* Financial Data Analysis
* Sentiment Analysis
* Recommendation Engine Design
* Dashboard Development
* Data Visualization Best Practices
* Combining Multiple Data Sources for Decision Making

---

# Tradeoffs

### Why Random Forest?

Random Forest was selected because it provides reliable performance, handles non-linear relationships effectively, and offers better explainability compared to complex deep learning models.

### Why Headline-Based Sentiment?

Analyzing full news articles increases processing time and complexity. Headline-based sentiment provides faster insights while maintaining reasonable accuracy.

### Why Streamlit?

Streamlit enables rapid development of interactive dashboards with minimal frontend implementation effort.

---

# Future Improvements

* LSTM-Based Deep Learning Models
* Technical Indicators (RSI, MACD, EMA)
* Portfolio Recommendation Engine
* Real-Time Notifications
* Multi-Stock Comparison
* Cloud Deployment
* AI Financial Assistant
* Transformer-Based NLP Models
* Personalized Risk Analysis
* Real-Time Market Intelligence

---

# Conclusion

This project demonstrates how Machine Learning and Sentiment Analysis can be integrated to build a practical stock decision-support system.

By combining historical stock performance with market sentiment analysis, the solution provides investors with actionable insights through a single intelligent platform, enabling faster and more informed investment decisions.

---

# Additional Resources

### Project Presentation
Please refer to the presentation included in this repository for detailed project explanation and design documentation.

### Demo Video
🎥 Loom Walkthrough:
https://www.loom.com/share/b8604b06e321462dafdd7f7f0e521509

---

Thank you for reviewing this project.


