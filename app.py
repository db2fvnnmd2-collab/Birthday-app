import streamlit as st

# 1. Page Config & Custom Styling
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

# 3. Persistent Header & Music Player
st.title("✨ A Special Birthday Adventure ✨")
st.subheader("For the one and only Nyamekye Nanny ❤️")
st.write("🎵 **Press play below to enjoy the soundtrack while you answer!**")
st.audio("John_Legend_-_All_of_You_(mp3.pm).mp3", format="audio/mp3")

st.divider()

# 4. Display Her Photo Prominently Above the Questions
st.image(
    "5f083b01-4cd5-4f6b-905c-d5f70870e864.jpeg", 
    caption="The Birthday Queen — Nyamekye Nanny ❤️", 
    use_container_width=True
)

st.divider()

# Progress Bar (Tracks question 1 through 10)
if st.session_state.step < 10:
    st.progress((st.session_state.step + 1) / 10)
    st.caption(f"Question {st.session_state.step + 1} of 10")

# --- QUESTION 1 ---
if st.session_state.step == 0:
    st.subheader("1️⃣ Where would you like us to go on your birthday trip, Nyamekye Nanny? ✈️🌴")
    choice = st.radio(
        "Select your dream destination:",
        ["🏖️ A cozy beach resort & relaxation", "🍽️ A luxury fine-dining dinner date", "🎢 An exciting theme park adventure", "🛋️ A quiet, romantic movie & spa night"],
        key="q1"
    )
    if st.button("Next Question ➡️"):
        st.session_state.answers['Destination'] = choice
        st.session_state.step = 1
        st.rerun()

# --- QUESTION 2 ---
elif st.session_state.step == 1:
    st.subheader("2️⃣ What birthday treat are you craving today, Nyamekye Nanny? 🍰")
    choice = st.radio(
        "Pick your favorite treat:",
        ["🎂 Double-chocolate birthday cake", "🍦 Ice cream & fresh waffles", "🍹 Fancy cocktails & gourmet appetizers", "🍫 Artisan chocolates & pastries"],
        key="q2"
    )
    if st.button("Next Question ➡️"):
        st.session_state.answers['Treat'] = choice
        st.session_state.step = 2
        st.rerun()

# --- QUESTION 3 ---
elif st.session_state.step == 2:
    st.subheader("3️⃣ What special gift would make your eyes light up, Nyamekye Nanny? 🎁")
    choice = st.radio(
        "Choose your gift:",
        ["👗 A stunning brand new outfit", "🛍️ An unlimited shopping spree card", "💐 Giant flower bouquet & handwritten note", "🤫 A secret mystery surprise!"],
        key="q3"
    )
    if st.button("Next Question ➡️"):
        st.session_state.answers['Gift'] = choice
        st.session_state.step = 3
        st.rerun()

# --- QUESTION 4 ---
elif st.session_state.step == 3:
    st.subheader("4️⃣ How should we start your birthday morning, Nyamekye Nanny? ☀️")
    choice = st.radio(
        "Select morning activity:",
        ["🛌 Breakfast in bed & warm tea", "☕ A cute coffee shop date", "💆‍♀️ Sleeping in late with zero alarms", "🌅 Watching the sunrise together"],
        key="q4"
    )
    if st.button("Next Question ➡️"):
        st.session_state.answers['Morning Start'] = choice
        st.session_state.step = 4
        st.rerun()

# --- QUESTION 5 ---
elif st.session_state.step == 4:
    st.subheader("5️⃣ What vibe are you feeling for your birthday outfit, Nyamekye Nanny? 👗")
    choice = st.radio(
        "Choose your style:",
        ["✨ Elegant & glamorous evening dress", "👟 Stylish, cozy casual wear", "🌸 Soft aesthetic pastel look", "🖤 Bold, trendy night-out outfit"],
        key="q5"
    )
    if st.button("Next Question ➡️"):
        st.session_state.answers['Outfit Vibe'] = choice
        st.session_state.step = 5
        st.rerun()

# --- QUESTION 6 ---
elif st.session_state.step == 5:
    st.subheader("6️⃣ What music vibe should play all day for you, Nyamekye Nanny? 🎶")
    choice = st.radio(
        "Pick your playlist style:",
        ["❤️ Romantic Love Ballads", "🔥 Upbeat Afrobeats & Dance Jam", "🎷 Chill R&B & Soul Melodies", "🎧 Acoustic Hits & Soft Pop"],
        key="q6"
    )
    if st.button("Next Question ➡️"):
        st.session_state.answers['Music Playlist'] = choice
        st.session_state.step = 6
        st.rerun()

# --- QUESTION 7 ---
elif st.session_state.step == 6:
    st.subheader("7️⃣ How do you want to spend the evening, Nyamekye Nanny? 🌙")
    choice = st.radio(
        "Choose evening plans:",
        ["🕯️ Candlelight dinner under the stars", "🍿 Cozy movie marathon with snacks", "🌃 Late night drive with city lights", "🎉 Party with favorite people"],
        key="q7"
    )
    if st.button("Next Question ➡️"):
        st.session_state.answers['Evening Plan'] = choice
        st.session_state.step = 7
        st.rerun()

# --- QUESTION 8 ---
elif st.session_state.step == 7:
    st.subheader("8️⃣ If you could make one big birthday wish right now, Nyamekye Nanny, what would it be? 🌠")
    choice = st.radio(
        "Pick your wish focus:",
        ["✨ Endless peace, happiness & good health", "🚀 Success & fulfilling all big dreams", "✈️ Endless travels & unforgettable memories", "💖 Everlasting love & joy"],
        key="q8"
    )
    if st.button("Next Question ➡️"):
        st.session_state.answers['Birthday Wish'] = choice
        st.session_state.step = 8
        st.rerun()

# --- QUESTION 9 ---
elif st.session_state.step == 8:
    st.subheader("9️⃣ What sweet beverage should we toast with, Nyamekye Nanny? 🥂")
    choice = st.radio(
        "Select drink of choice:",
        ["🍾 Sparkling Champagne / Wine", "🧃 Fresh Fruit Smoothie / Mocktail", "☕ Creamy Iced Latte / Boba", "🍹 Tropical Fruity Cocktails"],
        key="q9"
    )
    if st.button("Final Question ➡️"):
        st.session_state.answers['Birthday Drink'] = choice
        st.session_state.step = 9
        st.rerun()

# --- QUESTION 10 ---
elif st.session_state.step == 9:
    st.subheader("🔟 Final question! Are you ready to see your completed birthday itinerary, Nyamekye Nanny? 💖")
    choice = st.radio(
        "Ready?",
        ["YES! Show me everything! 🎉", "Absolutely ready! ✨"],
        key="q10"
    )
    if st.button("Reveal Birthday Summary! 👑"):
        st.session_state.answers['Ready Status'] = choice
        st.session_state.step = 10
        st.rerun()

# --- FINAL REVEAL PAGE ---
elif st.session_state.step == 10:
    st.balloons()
    st.header("🎂 Happy Birthday, Nyamekye Nanny! 🎉")
    st.success("✨ Your Official 10-Step Birthday Plan is Locked In! ✨")
    
    # Display full summary of choices
    for key, value in st.session_state.answers.items():
        if key != 'Ready Status':
            st.write(f"📌 **{key}:** {value}")
            
    st.divider()
    st.write("Hope your special day brings you all the blessings, laughter, and pure happiness in the world! 🥳✨")
    st.write("I love you Nyamekye Nanny❤️💕😩")
    
    st.write("")
    if st.button("🔄 Start Over"):
        st.session_state.step = 0
        st.session_state.answers = {}
        st.rerun()
