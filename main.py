import streamlit as st
import pandas as pd
from scipy.stats import poisson

st.set_page_config(page_title="NBA EV Predictor", layout="wide")

st.title("🏀 NBA Interactive EV Dashboard")
st.sidebar.header("Settings")
view_type = st.sidebar.selectbox("Choose Market", ["Player Props", "Game Spreads"])

# --- MOCK DATA ENGINE (Replace with your API calls) ---
def get_player_props():
    return pd.DataFrame({
        'Player': ['LeBron James', 'Victor Wembanyama', 'Luka Doncic'],
        'Prop': ['Points', 'Blocks', 'Assists'],
        'Line': [24.5, 3.5, 9.5],
        'Vegas Odds': [-110, +115, -125],
        'My Projected Avg': [27.2, 4.1, 10.8]
    })

# --- EV CALCULATION ---
def calculate_ev(line, my_avg, odds):
    # Calculate probability of 'Over' using Poisson
    prob_over = 1 - poisson.cdf(line, my_avg)
    
    # Convert American odds to multiplier
    multiplier = (100 / abs(odds)) if odds < 0 else (odds / 100)
    
    # EV = (Prob Win * Profit) - (Prob Loss * Stake)
    ev = (prob_over * multiplier) - ((1 - prob_over) * 1)
    return round(ev * 100, 2)

# --- UI LAYOUT ---
if view_type == "Player Props":
    df = get_player_props()
    df['EV (%)'] = df.apply(lambda x: calculate_ev(x['Line'], x['My Projected Avg'], x['Vegas Odds']), axis=1)
    
    st.subheader("High Value Player Props")
    # Highlight positive EV in green
    st.dataframe(df.style.background_gradient(subset=['EV (%)'], cmap='RdYlGn'))

elif view_type == "Game Spreads":
    st.subheader("Game Spread Analysis")
    st.info("Simulating 10,000 game outcomes...")
    # Add simulation logic here