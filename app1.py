import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

import plotly.graph_objects as go

from textblob import TextBlob


# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="AI Stock Prediction System",
    layout="wide"
)

st.title("📈 AI Stock Prediction System with News Sentiment Analysis")


# ---------------------------------------------------
# NEWS SENTIMENT FUNCTION
# ---------------------------------------------------

def get_news_sentiment(ticker):

    try:

        stock = yf.Ticker(ticker)

        news = stock.news

        if not news:

            return (
                pd.DataFrame(),
                0,
                "🟡 Neutral"
            )

        sentiment_scores = []

        news_data = []

        for article in news[:10]:

            title = ""

            try:

                # New yfinance format
                if "content" in article:

                    content = article["content"]

                    if isinstance(content, dict):

                        title = content.get(
                            "title",
                            ""
                        )

                # Old yfinance format
                if not title:

                    title = article.get(
                        "title",
                        ""
                    )

            except Exception:

                title = ""

            if not title:
                continue

            polarity = TextBlob(
                title
            ).sentiment.polarity

            sentiment_scores.append(
                polarity
            )

            if polarity > 0.1:

                sentiment = "🟢 Positive"

            elif polarity < -0.1:

                sentiment = "🔴 Negative"

            else:

                sentiment = "🟡 Neutral"

            news_data.append({

                "Headline": title,

                "Sentiment": sentiment,

                "Score": round(
                    polarity,
                    3
                )

            })

        if len(sentiment_scores) == 0:

            return (
                pd.DataFrame(),
                0,
                "🟡 Neutral"
            )

        avg_score = np.mean(
            sentiment_scores
        )

        if avg_score > 0.1:

            market_sentiment = "🟢 Bullish"

        elif avg_score < -0.1:

            market_sentiment = "🔴 Bearish"

        else:

            market_sentiment = "🟡 Neutral"

        return (
            pd.DataFrame(news_data),
            avg_score,
            market_sentiment
        )

    except Exception as e:

        st.error(
            f"News Error: {e}"
        )

        return (
            pd.DataFrame(),
            0,
            "🟡 Neutral"
        )


# ---------------------------------------------------
# USER INPUT
# ---------------------------------------------------

ticker = st.text_input(
    "Enter Stock Symbol",
    value="AAPL"
)

period = st.selectbox(
    "Select Data Period",
    [
        "1y",
        "2y",
        "5y",
        "10y"
    ]
)


# ---------------------------------------------------
# MAIN PROGRAM
# ---------------------------------------------------

if st.button("Analyze Stock"):
    try:

        data = yf.download(
            ticker,
            period=period,
            auto_adjust=True
        )

        if len(data) < 100:

            st.error(
                "Not enough data available."
            )

            st.stop()

        st.success(
            f"Data Loaded for {ticker}"
        )

        # ---------------------------------------------------
        # NEWS ANALYSIS
        # ---------------------------------------------------

        news_df, avg_sentiment, market_sentiment = (
            get_news_sentiment(
                ticker
            )
        )

        st.subheader(
            "📰 News Sentiment Analysis"
        )

        if not news_df.empty:

            st.dataframe(
                news_df,
                use_container_width=True
            )

            col_news1, col_news2 = st.columns(2)

            with col_news1:

                st.info(
                    f"""
### Overall Market Sentiment

{market_sentiment}

Average Sentiment Score:
{avg_sentiment:.3f}
"""
                )

            with col_news2:

                positive_count = (
                    news_df["Sentiment"]
                    .str.contains("Positive")
                    .sum()
                )

                negative_count = (
                    news_df["Sentiment"]
                    .str.contains("Negative")
                    .sum()
                )

                neutral_count = (
                    news_df["Sentiment"]
                    .str.contains("Neutral")
                    .sum()
                )

                st.info(
                    f"""
### News Statistics

🟢 Positive News: {positive_count}

🔴 Negative News: {negative_count}

🟡 Neutral News: {neutral_count}
"""
                )

        # ---------------------------------------------------
        # STOCK PRICE CHART
        # ---------------------------------------------------

        st.subheader(
            "Stock Price Chart"
        )

        fig = go.Figure()

        close_prices = data["Close"].squeeze()

        fig.add_trace(
            go.Scatter(
                x=close_prices.index,
                y=close_prices.values,
                mode="lines",
                name="Close Price"
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # ---------------------------------------------------
        # FEATURE ENGINEERING
        # ---------------------------------------------------

        df = pd.DataFrame()

        df["Close"] = (
            data["Close"]
            .squeeze()
        )

        for i in range(1, 11):

            df[f"Lag_{i}"] = (
                df["Close"]
                .shift(i)
            )

        df.dropna(
            inplace=True
        )

        # ---------------------------------------------------
        # TRAIN TEST SPLIT
        # ---------------------------------------------------

        train_size = int(
            len(df) * 0.8
        )

        train = df[:train_size]

        test = df[train_size:]

        X_train = train.drop(
            "Close",
            axis=1
        )

        y_train = train["Close"]

        X_test = test.drop(
            "Close",
            axis=1
        )

        y_test = test["Close"]

        # ---------------------------------------------------
        # MODEL TRAINING
        # ---------------------------------------------------

        model = RandomForestRegressor(
            n_estimators=500,
            random_state=42
        )

        model.fit(
            X_train,
            y_train
        )

        # ---------------------------------------------------
        # PREDICTIONS
        # ---------------------------------------------------

        predictions = model.predict(
            X_test
        )

        predictions = (
            predictions
            .flatten()
        )

        mae = mean_absolute_error(
            y_test,
            predictions
        )

        latest = (
            df.drop(
                "Close",
                axis=1
            )
            .iloc[-1:]
        )

        next_price = (
            model.predict(
                latest
            )[0]
        )

        current_price = float(
            data["Close"]
            .iloc[-1]
            .item()
        )

        profit_loss = (
            (
                next_price
                - current_price
            )
            / current_price
        ) * 100

        # ---------------------------------------------------
        # AI PREDICTION
        # ---------------------------------------------------

        st.subheader(
            "🤖 AI Prediction"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Current Price",
            f"${current_price:.2f}"
        )

        col2.metric(
            "Predicted Price",
            f"${next_price:.2f}"
        )

        col3.metric(
            "Expected Change %",
            f"{profit_loss:.2f}%"
        )

        st.write(
            f"Model MAE: {mae:.2f}"
        )

        # ---------------------------------------------------
        # BUY SELL HOLD
        # ---------------------------------------------------

                # ---------------------------------------------------
        # BUY SELL HOLD
        # ---------------------------------------------------

        score = 0

        # ML Prediction Score

        if profit_loss > 1:
            score += 1

        elif profit_loss < -1:
            score -= 1

        # News Sentiment Score

        if avg_sentiment > 0.10:
            score += 1

        elif avg_sentiment < -0.10:
            score -= 1

        # Final Recommendation

        if score >= 2:

            final_recommendation = "🚀 STRONG BUY"

        elif score == 1:

            final_recommendation = "🟢 BUY"

        elif score == 0:

            final_recommendation = "🟡 HOLD"

        elif score == -1:

            final_recommendation = "🔴 SELL"

        else:

            final_recommendation = "⚠️ STRONG SELL"

        st.success(
            f"Recommendation: {final_recommendation}"
        )

        # ---------------------------------------------------
        # ACTUAL VS PREDICTED
        # ---------------------------------------------------

        result_df = pd.DataFrame({
            "Actual": y_test,
            "Predicted": predictions
        })

        st.subheader(
            "Actual vs Predicted"
        )

        fig2 = go.Figure()

        fig2.add_trace(
            go.Scatter(
                x=result_df.index,
                y=result_df["Actual"],
                name="Actual"
            )
        )

        fig2.add_trace(
            go.Scatter(
                x=result_df.index,
                y=result_df["Predicted"],
                name="Predicted"
            )
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

        # ---------------------------------------------------
        # AI SUMMARY BOX
        # ---------------------------------------------------

        st.subheader(
            "🤖 AI Summary & Recommendation"
        )

        if final_recommendation in [
            "🚀 STRONG BUY",
            "🟢 BUY"
        ]:

            ai_summary = f"""
The AI model predicts a positive movement of
{profit_loss:.2f}%.

News sentiment is favorable.

Overall market sentiment is {market_sentiment}.

The stock shows bullish characteristics.
"""

        elif final_recommendation in [
            "⚠️ STRONG SELL",
            "🔴 SELL"
        ]:

            ai_summary = f"""
The AI model predicts a negative movement of
{abs(profit_loss):.2f}%.

News sentiment is unfavorable.

Overall market sentiment is {market_sentiment}.

The stock shows bearish characteristics.
"""

        else:

            ai_summary = f"""
The stock is showing mixed signals.

Expected movement:
{profit_loss:.2f}%.

News sentiment appears neutral.

The market direction is uncertain.
"""

        st.info(
            ai_summary
        )

        st.success(
            f"FINAL RECOMMENDATION: {final_recommendation}"
        )
    except Exception as e:

        st.error(
            str(e)
        )