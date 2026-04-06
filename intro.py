import streamlit as st
import yfinance as yf  
import pandas as pd
import pickle

df = yf.Ticker("MSFT").history(period="1d")
st.dataframe(df.head())

car_df = pd.read_csv('cars24-car-price.csv')
st.title("Car Price Predictor")
st.header("Datase Overview")
st.dataframe(car_df.head())