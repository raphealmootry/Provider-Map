import streamlit as st
import plotly.express as px
import pandas as pd

# 1. Setup the data
data = {
    'State': ['OH', 'PA', 'MD', 'NJ', 'NY', 'IL', 'NH', 'TX', 'FL', 'OK', 'CA'],
    'Heat_Level': [100, 90, 85, 80, 75, 60, 50, 20, 15, 10, 5], # 100 is hot (close), 5 is cold
    'Suppliers': [
        "WGL Energy", 
        "Snyder Brothers Inc.", 
        "Constellation", 
        "IDT Energy", 
        "SmartestEnergy, Energo, SFE, Hudson Energy",
        "Homefield Energy",
        "Sprague",
        "Direct Energy, NRG, TXU, Dynegy, Shell, ENGIE, Champion, Spark, Freepoint, APG&E, Chariot, Symmetry, YEP",
        "NextEra Energy / Gexa",
        "Clearwater Enterprises",
        "Gridmatic"
    ]
}

df = pd.DataFrame(data)

# 2. Streamlit Title
st.set_page_config(page_title="Cleveland Supplier Heatmap", layout="wide")
st.title("🔥 Energy Supplier Heatmap (Proximity to Cleveland)")

# 3. Create the Map
fig = px.choropleth(
    df,
    locations='State',
    locationmode="USA-states",
    color='Heat_Level',
    color_continuous_scale="RdBu_r",  # Red-to-Blue reversed (Red = High/Hot)
    scope="usa",
    hover_data={'State': True, 'Heat_Level': False, 'Suppliers': True},
    labels={'Heat_Level': 'Proximity Scale'}
)

# Customize the map look
fig.update_layout(
    geo_scope='usa',
    margin={"r":0,"t":50,"l":0,"b":0},
    height=600
)

# 4. Display in Streamlit
st.plotly_chart(fig, use_container_width=True)
st.write("### Supplier List by State")
st.table(df[['State', 'Suppliers']])
