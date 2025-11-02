import streamlit as st

st.title("🏨 Hotel Booking System")
st.sidebar.header("Navigation")

page = st.sidebar.selectbox("Go to", ["Home", "Book a Room", "View Bookings"])

if page == "Home":
    st.write("Welcome to the Hotel Booking System.")
    st.image("https://cdn.pixabay.com/photo/2017/03/27/14/56/hotel-2179628_1280.jpg", use_container_width=True)

elif page == "Book a Room":
    st.subheader("Book Your Room")
    name = st.text_input("Guest Name")
    room_type = st.selectbox("Room Type", ["Single", "Double", "Suite"])
    nights = st.number_input("Number of Nights", min_value=1, max_value=30)
    if st.button("Confirm Booking"):
        st.success(f"Booking confirmed for {name} ({room_type}) for {nights} nights!")

elif page == "View Bookings":
    st.subheader("View Bookings")
    st.info("This is a demo version. Bookings will appear here after backend integration.")
