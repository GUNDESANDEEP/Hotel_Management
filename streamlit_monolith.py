import streamlit as st
import json
import os

st.set_page_config(page_title="Hotel Booking System", page_icon="🏨", layout="wide")

st.title("🏨 Hotel Booking System (Monolithic Version)")
st.sidebar.header("Navigation")

# File to store booking data
DATA_FILE = "bookings.json"

# Function to load bookings
def load_bookings():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

# Function to save bookings
def save_bookings(bookings):
    with open(DATA_FILE, "w") as f:
        json.dump(bookings, f, indent=4)

page = st.sidebar.selectbox("Go to", ["Home", "Book a Room", "View Bookings"])

if page == "Home":
    st.write("Welcome to the **Hotel Booking System**!")
    st.image("https://cdn.pixabay.com/photo/2017/03/27/14/56/hotel-2179628_1280.jpg", use_container_width=True)
    st.markdown("#### Manage hotel bookings easily in one place (Monolithic Architecture).")

elif page == "Book a Room":
    st.subheader("📝 Book a Room")
    name = st.text_input("Guest Name")
    room_type = st.selectbox("Room Type", ["Single", "Double", "Suite"])
    nights = st.number_input("Number of Nights", min_value=1, max_value=30)
    contact = st.text_input("Contact Number")

    if st.button("Confirm Booking"):
        if name and contact:
            new_booking = {"name": name, "room_type": room_type, "nights": nights, "contact": contact}
            bookings = load_bookings()
            bookings.append(new_booking)
            save_bookings(bookings)
            st.success(f"✅ Booking confirmed for {name} ({room_type}) for {nights} nights!")
        else:
            st.error("⚠️ Please enter your name and contact number.")

elif page == "View Bookings":
    st.subheader("📋 Current Bookings")
    bookings = load_bookings()
    if bookings:
        for i, b in enumerate(bookings, 1):
            st.write(f"**{i}. {b['name']}** — {b['room_type']} ({b['nights']} nights) — 📞 {b['contact']}")
    else:
        st.info("No bookings found yet.")
