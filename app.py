import streamlit as st

# 1. Page Configuration & Custom Styling
st.set_page_config(
    page_title="Special Birthday Surprise for Nyamekye Nanny! 🎉",
    page_icon="👑",
    layout="centered"
)

st.markdown("""
    <style>
    .main { text-align: center; }
    div.stButton > button {
        width: 100%;
        border-radius: 25px;
        height: 3.2em;
        background-color: #FF4B4B;
        color: white;
        font-weight: bold;
        font-size: 16px;
        border: none;
        box-shadow: 0px 4px 10px rgba(0,0,0,0.15);
    }
    div.stButton > button:hover {
        background-color: #E03E3E;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

# 2. Session State Initialization
if 'step' not in st.session_state:
    st.session_state.step = 0
if 'answers' not in st.session_state:
    st.session_state.answers = {}

# 3. Persistent Header & Soundtrack (Plays continuously above questions)
st.title("✨ A Special Birthday Adventure ✨")
st.subheader("For the one and only Nyamekye Nanny ❤️")
st.write("🎵 **Press play below to enjoy the soundtrack while you answer!**")

# Audio control remains persistent across all question steps
st.audio("John_Legend_-_All_of_You_(mp3.pm).mp3", format="audio/mp3")

st.divider()

# --- QUESTION 1 ---
if st.session_state.step == 0:
    st.header("1️⃣ First question... Where do you want to visit on your birthday? ✈️🌴")
    
    choice = st.radio(
        "Select your dream destination:",
        [
            "🏖️ A cozy beach resort & relaxation",
            "🍽️ A luxury fine-dining dinner date",
            "🎢 An exciting theme park adventure",
            "🛋️ A quiet, romantic movie & spa night"
        ],
        key="q1"
    )
    
    st.write("")
    if st.button("Next Question ➡️"):
        st.session_state.answers['destination'] = choice
        st.session_state.step = 1
        st.rerun()

# --- QUESTION 2 ---
elif st.session_state.step == 1:
    st.header("2️⃣ What is your ideal birthday treat today? 🍰")
    
    choice = st.radio(
        "Pick your favorite treat:",
        [
            "🎂 Double-chocolate birthday cake",
            "🍦 Ice cream & fresh waffles",
            "🍹 Fancy cocktails & gourmet appetizers",
            "🍫 Artisan chocolates & pastries"
        ],
        key="q2"
    )
    
    st.write("")
    if st.button("Next Question ➡️"):
        st.session_state.answers['treat'] = choice
        st.session_state.step = 2
        st.rerun()

# --- QUESTION 3 ---
elif st.session_state.step == 3:
    pass

elif st.session_state.step == 2:
    st.header("3️⃣ Pick a special birthday gift: 🎁")
    
    choice = st.radio(
        "What are we getting you?",
        [
            "👗 A stunning brand new outfit",
            "🛍️ An unlimited shopping spree card",
            "💐 Giant flower bouquet & handwritten note",
            "🤫 A secret surprise gift!"
        ],
        key="q3"
    )
    
    st.write("")
    if st.button("Reveal My Birthday Plan! 🎉"):
        st.session_state.answers['gift'] = choice
        st.session_state.step = 3
        st.rerun()

# --- FINAL REVEAL PAGE ---
elif st.session_state.step == 3:
    st.balloons()
    st.header("🎂 Happy Birthday, Nyamekye Nanny! 🎉")
    
    # Photo display
    st.image(
        "5f083b01-4cd5-4f6b-905c-d5f70870e864.jpeg", 
        caption="Celebrating the Birthday Queen ❤️", 
        use_container_width=True
    )
    
    st.success("✨ Your Official Birthday Plan is Locked In! ✨")
    st.write(f"📌 **Destination:** {st.session_state.answers.get('destination')}")
    st.write(f"📌 **Special Treat:** {st.session_state.answers.get('treat')}")
    st.write(f"📌 **Selected Gift:** {st.session_state.answers.get('gift')}")
    
    st.divider()
    st.write("Hope your special day brings you all the blessings, laughter, and pure happiness in the world! 🥳✨")
    st.write("I love you Nyamekye Nanny❤️💕😩")
    
    st.write("")
    if st.button("🔄 Play Again"):
        st.session_state.step = 0
        st.session_state.answers = {}
        st.rerun()
