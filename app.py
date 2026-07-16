import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Load Data
# Assuming you have 'oil_data.csv' and 'Major events.csv'
df = pd.read_csv('your_oil_price_file.csv')
df['Date'] = pd.to_datetime(df['Date'])

events_df = pd.read_csv('Data/Major events.csv')
events_df['Start date'] = pd.to_datetime(events_df['Start date'], dayfirst=True, errors='coerce')

st.title("Brent Oil Price Analysis Dashboard")

# 2. Sidebar Filter for Events
st.sidebar.header("Explore Events")
selected_event = st.sidebar.selectbox("Select a Major Event", events_df['Events'])

# Get details for selected event
event_info = events_df[events_df['Events'] == selected_event].iloc[0]
st.sidebar.write(f"**Description:** {event_info['Description']}")
st.sidebar.write(f"**Start Date:** {event_info['Start date'].date()}")

# 3. Filter Data based on selection (Zoom into a 6-month window around the event)
event_date = event_info['Start date']
mask = (df['Date'] >= event_date - pd.Timedelta(days=90)) & (df['Date'] <= event_date + pd.Timedelta(days=90))
filtered_df = df[mask]

# 4. Display Chart
st.subheader(f"Price Trend around: {selected_event}")
fig = px.line(filtered_df, x='Date', y='Price', title=f"Price volatility around {selected_event}")
# Add a vertical line for the event date
fig.add_vline(x=event_date, line_dash="dash", line_color="red", annotation_text="Event Start")

st.plotly_chart(fig, use_container_width=True)

# 5. Display Model Change Point (Static for now)
st.subheader("Bayesian Model Insights")
st.info("The model detected a structural change point on 2005-12-14.")