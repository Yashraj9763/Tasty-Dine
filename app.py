import streamlit as st

st.set_page_config(page_title="Restaurant", page_icon="🍽️", layout="wide")

# ---------------- CSS Styling ----------------
st.markdown("""
<style>

/* Animated background */
.stApp {
    background: linear-gradient(-45deg, #1a1a1a, #2b2b2b, #3a1c1c, #1c3a2e);
    background-size: 400% 400%;
    animation: gradientBG 12s ease infinite;
    color: white;
}

/* Background animation */
@keyframes gradientBG {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}

/* Title */
.title {
    font-size: 55px;
    font-weight: bold;
    text-align: center;
    margin-top: 20px;
    animation: fadeIn 2s ease-in-out;
}

.subtitle {
    text-align: center;
    font-size: 20px;
    opacity: 0.8;
    animation: fadeIn 3s ease-in-out;
}

@keyframes fadeIn {
    from {opacity: 0; transform: translateY(-20px);}
    to {opacity: 1; transform: translateY(0);}
}

/* Cards */
.card {
    background: rgba(255,255,255,0.08);
    padding: 20px;
    border-radius: 15px;
    transition: 0.3s;
    backdrop-filter: blur(10px);
    margin: 10px;
}

.card:hover {
    transform: scale(1.05);
    background: rgba(255,255,255,0.15);
}

/* Button */
.stButton>button {
    background: #ffb703;
    color: black;
    font-weight: bold;
    border-radius: 10px;
    padding: 10px 20px;
    transition: 0.3s;
}

.stButton>button:hover {
    background: #fb8500;
    transform: scale(1.05);
}

</style>
""", unsafe_allow_html=True)

# ---------------- Header ----------------
st.markdown("<div class='title'>🍽️ Royal Spice Restaurant</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Delicious food • Cozy ambience • Unforgettable taste</div>", unsafe_allow_html=True)

st.write("")

# ---------------- Menu Section ----------------
st.subheader("📜 Our Menu")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="card">
        <h3>🍕 Italian Delight</h3>
        <p>Pizza, Pasta, Garlic Bread</p>
        <p><b>₹299 - ₹599</b></p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <h3>🍛 Indian Special</h3>
        <p>Biryani, Butter Chicken, Paneer</p>
        <p><b>₹199 - ₹499</b></p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
        <h3>🍔 Fast Food</h3>
        <p>Burgers, Fries, Wraps</p>
        <p><b>₹99 - ₹299</b></p>
    </div>
    """, unsafe_allow_html=True)

st.write("---")

# ---------------- Booking Section ----------------
st.subheader("📅 Table Reservation")

name = st.text_input("Your Name")
people = st.number_input("Number of People", min_value=1, max_value=20, step=1)
date = st.date_input("Booking Date")
time = st.time_input("Booking Time")

if st.button("Reserve Table 🍽️"):
    if name:
        st.success(f"Table reserved for {name}! 🎉 See you soon at Royal Spice.")
    else:
        st.error("Please enter your name.")

st.write("---")

# ---------------- Footer ----------------
st.markdown("<center>❤️ Made with Streamlit | Royal Spice Restaurant</center>", unsafe_allow_html=True)