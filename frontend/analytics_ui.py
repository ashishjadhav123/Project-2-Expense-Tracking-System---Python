import streamlit as st
from datetime import datetime, timedelta
import requests
import pandas as pd

API_URL = "http://localhost:8000"

def analytics_ui_tab():
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Start Date", datetime.today() - timedelta(days=1))
    with col2:
        ens_date = st.date_input("End Date", datetime.today())

    if st.button("Get Analytics"):
        payload = {
            "start_date": start_date.strftime("%Y-%m-%d"),
            "end_date": ens_date.strftime("%Y-%m-%d")
        }
        response = requests.post(f"{API_URL}/analytics", json=payload)
        response = response.json()

        df = pd.DataFrame.from_dict(response, orient='index')
        df = df.round({'total': 2, 'percentage': 2})
        df = df.reset_index().rename(columns={'index': 'Category'})

        # df['total'] = df['total'].round(2)
        # df['percentage'] = df['percentage'].round(2)

        df_sorted = df.sort_values(by=['percentage'], ascending=False)
        st.title('Expense breakdown by category')
        st.bar_chart(data=df_sorted.set_index('Category')['percentage'], use_container_width=True)

        st.table(df)
        # st.write(response)