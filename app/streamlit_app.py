import streamlit as st
from household_budget.reader import register_raw_data
import household_budget.db_utils as utils

ctx = utils.get_conn()

register_raw_data()

utils.init_sql_views(conn)

st.header("Callejas Financial App")


categories, merchants, transactions = st.tabs(
    [   
        "categories",
        "merchants", 
        "transactions"
    ]
)

with categories:
    st.dataframe(
        conn.sql("SELECT * FROM categories").df()
    )

with merchants:

    merchant_name = st.text_input("Merchant name")

    category_name = st.selectbox(
        "Category",
        conn.execute(
            """
            SELECT category_name
            FROM categories
            ORDER BY category_name
            """
        ).df()["category_name"],
    )

    if st.button("Create merchant"):
        utils.create_merchant(
            conn=conn,
            merchant_name=merchant_name,
            category_name=category_name,
        )


    st.subheader("raw merchant to resolved")

    merchant_description = st.selectbox(
        "Unresolved merchant",
        conn.execute(
            """
            SELECT merchant_description
            FROM unresolved_merchants
            ORDER BY merchant_description
            """
        ).df()["merchant_description"],
    )

    merchant_name = st.selectbox(
        "Resolved merchant",
        conn.execute(
            """
            SELECT merchant_name
            FROM merchants
            ORDER BY merchant_name
            """
        ).df()["merchant_name"],
    )

    if st.button("Resolve merchant"):
        utils.resolve_merchant(
            conn=conn,
            merchant_description=merchant_description,
            merchant_name=merchant_name,
        )

    st.dataframe(
        conn.sql("SELECT * FROM merchants").df()
    )

    st.dataframe(
        conn.sql("SELECT * FROM merchant_xref").df()
    )

    st.dataframe(
        conn.sql("SELECT * FROM unresolved_merchants").df()
    )   

with transactions:
    st.dataframe(
        conn.sql("SELECT * FROM resolved_transactions").df()
    )




