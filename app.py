import streamlit as st

st.title("Tiny Shop — Order calculator")
st.caption("Learning demo using sample values.")

price = st.number_input(
    "Price per item (€)",
    min_value=0.0,
    value=12.0,
    step=0.50,
)

quantity = st.slider("Quantity", 1, 20, 2)
discount = st.slider("Discount (%)", 0, 50, 10)

subtotal = price * quantity
total = subtotal * (1 - discount / 100)

st.metric("Order total", f"€{total:.2f}")

if st.checkbox("Show calculation"):
    st.write(f"Subtotal: €{subtotal:.2f}")
    st.write(f"Discount: {discount}%")
    st.write(f"Final total: €{total:.2f}")
