
import streamlit as st
import pandas as pd
import joblib

model = joblib.load("purchase_amount_model.pkl")

st.title("Customer Purchase Amount Predictor")

age = st.number_input("Age", min_value=18, max_value=100, value=30)
gender = st.selectbox("Gender", ["Male", "Female"])
item_purchased = st.text_input("Item Purchased", "Jacket")
category = st.selectbox("Category", ["Clothing", "Accessories", "Footwear", "Outerwear"])
location = st.text_input("Location", "California")
size = st.selectbox("Size", ["S", "M", "L", "XL"])
color = st.text_input("Color", "Blue")
season = st.selectbox("Season", ["Spring", "Summer", "Autumn", "Winter"])
review_rating = st.slider("Review Rating", min_value=1.0, max_value=5.0, value=4.0, step=0.1)
subscription_status = st.selectbox("Subscription Status", ["Yes", "No"])
shipping_type = st.selectbox("Shipping Type", ["Free Shipping", "Standard", "Express", "Store Pickup", "Next Day Air", "2-Day Shipping"])
discount_applied = st.selectbox("Discount Applied", ["Yes", "No"])
promo_code_used = st.selectbox("Promo Code Used", ["Yes", "No"])
previous_purchases = st.number_input("Previous Purchases", min_value=0, max_value=100, value=10)
payment_method = st.selectbox("Payment Method", ["Credit Card", "Bank Transfer", "PayPal", "Venmo", "Cash", "Debit Card"])
frequency_of_purchases = st.selectbox("Frequency of Purchases", ["Weekly", "Bi-Weekly", "Fortnightly", "Monthly", "Quarterly", "Every 3 Months", "Annually"])

input_df = pd.DataFrame([{
    "Age": age,
    "Gender": gender,
    "Item Purchased": item_purchased,
    "Category": category,
    "Location": location,
    "Size": size,
    "Color": color,
    "Season": season,
    "Review Rating": review_rating,
    "Subscription Status": subscription_status,
    "Shipping Type": shipping_type,
    "Discount Applied": discount_applied,
    "Promo Code Used": promo_code_used,
    "Previous Purchases": previous_purchases,
    "Payment Method": payment_method,
    "Frequency of Purchases": frequency_of_purchases
}])

input_df["Age_Group"] = pd.cut(
    input_df["Age"],
    bins=[0, 25, 40, 60, 120],
    labels=["Young", "Adult", "Mid-age", "Senior"]
)
input_df["Promo_Discount_Flag"] = (
    input_df["Promo Code Used"].astype(str) + "_" + input_df["Discount Applied"].astype(str)
)

prediction = model.predict(input_df)[0]
st.metric("Predicted Purchase Amount (USD)", f"${prediction:.2f}")
