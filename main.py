import streamlit as st
import pandas as pd

st.set_page_config(page_title="Menu Profitability Analyzer", page_icon="🍽️")

st.title("🍽️ Menu Profitability Analyzer")

# 1. Input Form
st.subheader("Add a Dish")

dish_name = st.text_input("Dish Name")
cost = st.number_input("Ingredient Cost ($)", min_value=0.0, value=2.0)
price = st.number_input("Selling Price ($)", min_value=0.0, value=8.0)
sold = st.number_input("Number Sold", min_value=0, value=50)

# Store data in memory
if "dishes" not in st.session_state:
    st.session_state.dishes = []

if st.button("Add Dish"):
    if dish_name:
        st.session_state.dishes.append({
            "Dish": dish_name,
            "Cost": cost,
            "Price": price,
            "Sold": sold
        })
        st.success(f"Added {dish_name}!")
    else:
        st.warning("Please type a dish name first.")

# 2. Analyze & Categorize
if st.session_state.dishes:
    df = pd.DataFrame(st.session_state.dishes)

    # Simple Calculations
    df["Profit"] = df["Price"] - df["Cost"]
    df["Margin (%)"] = (df["Profit"] / df["Price"]) * 100

    # Decision Rules (Categorizing into the 4 boxes)
    avg_sold = df["Sold"].mean()

    def categorize(row):
        high_sales = row["Sold"] >= avg_sold
        high_profit = row["Margin (%)"] >= 50.0

        if high_sales and high_profit:
            return "🔥 PROMOTE (Superstar)"
        elif high_sales and not high_profit:
            return "⚠️ REPRICE (Raise Price)"
        elif not high_sales and high_profit:
            return "💡 REMARKET (Hidden Gem)"
        else:
            return "❌ REMOVE (Trash)"

    df["Action"] = df.apply(categorize, axis=1)

    st.markdown("---")
    st.subheader("Results Table")
    st.dataframe(df)

    if st.button("Clear Table"):
        st.session_state.dishes = []
        st.rerun()