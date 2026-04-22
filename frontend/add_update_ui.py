import streamlit as st
from datetime import datetime
import requests

API_URL = "http://localhost:8000"

def add_update_ui_tab():
    selected_date = st.date_input("Enter Date: ", datetime.today(), label_visibility='collapsed')
    response = requests.get(f"{API_URL}/expenses/{selected_date}")
    if response.status_code == 200:
        existing_expenses = response.json()
        # st.write(existing_expenses)
    else:
        st.error("Failed to fetch expense data of: {}".format(selected_date))
        existing_expenses = []

    list_category = ['Rent', 'Food', 'Shopping', 'Entertainment', 'Other']

    with st.form(key='expense_form'):

        col_amount, col_category, col_notes = st.columns(3)

        with col_amount:
            st.subheader("Amount")
        with col_category:
            st.subheader("Category")
        with col_notes:
            st.subheader("Notes")

        all_expenses = []

        for i in range(5):

            if i < len(existing_expenses):
                amount = existing_expenses[i]['amount']
                category = existing_expenses[i]['category']
                notes = existing_expenses[i]['notes']
                # st.write(amount)
                # st.write(category)
                # st.write(list_category.index(category))
            else:
                amount = 0.0
                category = 'Shopping'
                notes = ''

            # col_amount, col_category, col_notes = st.columns(3)

            with col_amount:
                # Use float() to ensure type consistency
                amount_input = st.number_input(
                    label="Amount Input",
                    min_value=0.0,
                    step=1.0,
                    value=float(amount),
                    key=f"amount_{selected_date}_{i}",
                    label_visibility='collapsed'
                )

            with col_category:
                # Ensure category is actually in the list before finding index
                cat_index = list_category.index(category) if category in list_category else 0
                category_input = st.selectbox(
                    label="Category Select",
                    options=list_category,
                    index=cat_index,
                    key=f"category_{selected_date}_{i}",
                    label_visibility='collapsed'
                )

            with col_notes:
                # Changed label from "" to "Notes Input"
                notes_input = st.text_input(
                    label="Notes Input",
                    value=str(notes) if notes else "",
                    key=f"notes_{selected_date}_{i}",
                    label_visibility='collapsed'
                )

            all_expenses.append(
                {
                    'amount': amount_input,
                    'category': category_input,
                    'notes': notes_input
                }
            )

        submit_button = st.form_submit_button()
        if submit_button:
            filter_expenses = [expense for expense in all_expenses if expense['amount'] > 0]

            requests.post(f"{API_URL}/expenses/{selected_date}", json=filter_expenses)
            if response.status_code == 200:
                st.success("Successfully insert expense data of: {}".format(selected_date))
            else:
                st.error("Failed to insert expense data of: {}".format(selected_date))