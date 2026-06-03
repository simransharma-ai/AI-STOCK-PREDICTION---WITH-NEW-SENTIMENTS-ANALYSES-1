import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
import plotly.graph_objects as go

st.set_page_config(
    page_title="AI Stock Prediction System",
    layout="wide"
)

st.title("📈 AI Stock Prediction System")

ticker = st.text_input(
    "Enter Stock Symbol",
    value="AAPL"
)

period = st.selectbox(
    "Select Data Period",
    ["1y", "2y", "5y", "10y"]
)

if st.button("Analyze Stock"):

    try:
        data = yf.download(
            ticker,
            period=period,
            auto_adjust=True
        )

        if len(data) < 100:
            st.error("Not enough data available.")
            st.stop()

        st.success(f"Data Loaded for {ticker}")

        st.subheader("Stock Price Chart")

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

        df = pd.DataFrame()
        df["Close"] = data["Close"].squeeze()

        for i in range(1, 11):
            df[f"Lag_{i}"] = df["Close"].shift(i)

        df.dropna(inplace=True)

        train_size = int(len(df) * 0.8)

        train = df[:train_size]
        test = df[train_size:]

        X_train = train.drop("Close", axis=1)
        y_train = train["Close"]

        X_test = test.drop("Close", axis=1)
        y_test = test["Close"]

        model = RandomForestRegressor(
            n_estimators=500,
            random_state=42
        )

        model.fit(X_train, y_train)

        predictions = model.predict(X_test)
        predictions = predictions.flatten()
        mae = mean_absolute_error(
            y_test,
            predictions
        )

        latest = df.drop(
            "Close",
            axis=1
        ).iloc[-1:]

        next_price = model.predict(
            latest
        )[0]

        current_price = float(data["Close"].iloc[-1].item())
        

        profit_loss = (
            (next_price - current_price)
            / current_price
        ) * 100

        st.subheader("AI Prediction")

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

        if profit_loss > 2:
            st.success(
                "BUY SIGNAL 🚀"
            )

        elif profit_loss < -2:
            st.error(
                "SELL SIGNAL 🔻"
            )

        else:
            st.warning(
                "HOLD SIGNAL ⏳"
            )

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

    except Exception as e:
        st.error(str(e))