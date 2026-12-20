
import streamlit as st

st.title("☕ Welcome to Cozy Cup!")

st.subheader("Restaurant Ordering System")

st.write("Welcome! Enjoy our delicious food.")

st.success("Our restaurant is open!")


# Restaurant Menu

st.divider()

st.header("🍽️ Our Restaurant Menu")

menu = {
    "Pizza": 80,
    "Pasta": 60,
    "Burger": 40,
    "Sandwich": 45,
    "Coffee": 20,
    "Cold Coffee": 35,
    "Tea": 15,
    "French Fries": 50,
    "Ice Cream": 60,
    "Milkshake": 70,
    "Cold Drink": 30
}


# Attractive Menu Cards

st.header("🍽️ Explore Our Menu")

food_images = {
    "Pizza": "🍕",
    "Pasta": "🍝",
    "Burger": "🍔",
    "Sandwich": "🥪",
    "Coffee": "☕",
    "Cold Coffee": "🧋",
    "Tea": "🍵",
    "French Fries": "🍟",
    "Ice Cream": "🍦",
    "Milkshake": "🥤",
    "Cold Drink": "🥤"
}

cols = st.columns(3)

for index, (item, price) in enumerate(menu.items()):

    with cols[index % 3]:

        with st.container(border=True):

            st.subheader(food_images[item])

            st.write(f"**{item}**")

            st.write(f"Price: ₹{price}")



# Food Selection

st.divider()

st.header("🛒 Place Your Order")

selected_item = st.selectbox(
    "Select your food item:",
    list(menu.keys())
)

st.write("You selected:", selected_item)

st.write("Price: ₹", menu[selected_item])


# Quantity Selection

st.subheader("Select Quantity")

quantity = st.number_input(
    "How many items do you want?",
    min_value=1,
    max_value=20,
    value=1
)

# Calculate total price

total_price = menu[selected_item] * quantity

st.write("Quantity:", quantity)

st.success(f"Total Price: ₹{total_price}")


# Initialize shopping cart

if "cart" not in st.session_state:
    st.session_state.cart = {}

# Add to Cart button

if st.button("🛒 Add to Cart"):

    if selected_item in st.session_state.cart:

        st.session_state.cart[selected_item] += quantity

    else:

        st.session_state.cart[selected_item] = quantity

    st.success(f"{selected_item} added to your cart!")



# Shopping Cart

st.divider()

st.header("🛒 Your Shopping Cart")

if st.session_state.cart:

    total = 0

    for item, qty in st.session_state.cart.items():

        price = menu[item]
        subtotal = price * qty
        total += subtotal

        st.write(f"{item} x {qty} = ₹{subtotal}")

    st.divider()

    st.subheader(f"Total Amount: ₹{total}")

    # Place Order Button
    if st.button("Place Order ✅"):

        st.session_state.cart = {}

        st.success("Your order has been placed successfully!")

        st.balloons()

    # Clear Cart Button
    if st.button("Clear Cart 🗑️"):

        st.session_state.cart = {}

        st.rerun()

else:

    st.info("Your cart is empty! Please add items.")






