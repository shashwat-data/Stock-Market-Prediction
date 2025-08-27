import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
#from sklearn.model_selection import train_test_split
#from sklearn.ensemble import RandomForestRegressor
#from sklearn.metrics import mean_squared_error
import matplotlib.pyplot as plt

st.title("Stock Market Price Prediction")
#st.header("Predict future stock prices using historical data")
#st.subheader("Enter Stock Ticker Symbol")

start_date = st.date_input("Start Date", value=pd.to_datetime("2020-01-01"))
end_date = st.date_input("End Date", value=pd.to_datetime("today"))

#symbol =  "AAPL"  # Default symbol

#ticker_symbol = st.text_input("Stock Ticker Symbol", value=symbol)


ticker_symbol = st.selectbox("Select Stock Ticker Symbol", 
                                 options=["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA", "META", "NFLX", "NVDA", "JPM", "V"])



ticker_data = yf.Ticker(ticker_symbol)
ticker_df = ticker_data.history(start=start_date, end=end_date)

st.dataframe(ticker_df)



# Let's create some charts

st.write(f"### Closing Price Chart{ticker_symbol}")
st.line_chart(ticker_df['Close'])

st.write(f"### Volume Chart for {ticker_symbol}")
st.bar_chart(ticker_df['Volume'])


col1, col2 = st.columns(2)
with col1:
    st.write(f'### Moving Average (20 days) for {ticker_symbol}')
    ticker_df['MA20'] = ticker_df['Close'].rolling(window=20).mean()
    st.line_chart(ticker_df[['Close', 'MA20']])

with col2:
    st.write(f'### Moving Average (50 days) for {ticker_symbol}')
    ticker_df['MA50'] = ticker_df['Close'].rolling(window=50).mean()
    st.line_chart(ticker_df[['Close', 'MA50']])

