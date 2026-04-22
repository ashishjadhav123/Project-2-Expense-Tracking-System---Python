import streamlit as st
from add_update_ui import add_update_ui_tab
from analytics_ui import analytics_ui_tab
from analytics_by_month import analytics_month_tab

st.title("Expense Tracking System")

tab1, tab2, tab3 = st.tabs(['Add/Update', 'Analytics', 'Analytics By Month'])

with tab1:
    add_update_ui_tab()

with tab2:
    analytics_ui_tab()

with tab3:
    analytics_month_tab()

