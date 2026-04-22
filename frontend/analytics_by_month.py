import streamlit as st
from datetime import datetime, timedelta
import requests
import pandas as pd

API_URL = "http://localhost:8000"

def analytics_month_tab():
    response = requests.get(f"{API_URL}/month_expenses")
    response = response.json()
    # st.write(response)

    df = pd.DataFrame(response)

    df_sorted = df.sort_values(by=['total_amount'], ascending=False)
    st.title('Expense Breakdown by Month')
    st.bar_chart(data=df_sorted.set_index('month_name')['total_amount'], use_container_width=True)

    st.table(df)