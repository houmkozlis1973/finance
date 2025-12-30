import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go

# 1. Βασικές Ρυθμίσεις
st.set_page_config(page_title="Finance Dashboard", layout="wide")
st.title("📊 Financial Analytics App")
st.write("Αν βλέπετε αυτό το μήνυμα, η εφαρμογή λειτουργεί σωστά!")

# 2. Sidebar για επιλογή μετοχής
ticker = st.sidebar.text_input("Γράψτε το Σύμβολο (Ticker):", "AAPL")

# 3. Λήψη Δεδομένων
st.info(f"Γίνεται λήψη δεδομένων για: {ticker}...")
data = yf.download(ticker, period="1y")

# 4. Έλεγχος και Εμφάνιση
if not data.empty:
    # Εμφάνιση Τιμής
    current_price = data['Close'].iloc[-1]
    st.metric(label=f"Τρέχουσα Τιμή {ticker}", value=f"${float(current_price):.2f}")
    
    # Δημιουργία και Εμφάνιση Γραφήματος (ΑΥΤΟ ΕΛΕΙΠΕ)
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=data.index, y=data['Close'], name="Τιμή Κλεισίματος"))
    fig.update_layout(template="plotly_dark", title=f"Ιστορικό Τιμών {ticker}")
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Εμφάνιση Πίνακα
    st.write("Τελευταίες 5 ημέρες:", data.tail())
else:
    st.error("Δεν βρέθηκαν δεδομένα. Παρακαλώ ελέγξτε αν το σύμβολο είναι σωστό (π.χ. AAPL, TSLA, BTC-USD).")