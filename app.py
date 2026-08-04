import streamlit as st

# 1. Page Configuration (Mobile Title and Favicon)
st.set_page_config(
    page_title="Happy Birthday! 🎉",
    page_icon="🎂",
    layout="centered"
)

# 2. Header & Confetti Animation
st.balloons()
st.title("🎂 Happy Birthday! 🎉")
st.subheader("Wishing you an incredible day filled with love and joy!")

# 3. Audio Player
# Place your 'background_music.mp3' in the same folder, or use an online MP3 URL
st.write("🎵 Press play for your birthday soundtrack:")
st.audio("background_music.mp3", format="audio/mpeg", loop=True)

st.divider()

# 4. Photo Gallery / Image Display
# Replace 'photo1.jpg' with a photo file in your directory or an online image URL
try:
    st.image("photo1.jpg", caption="Celebrating your special day!", use_container_width=True)
except Exception:
    st.info("📷 Place 'photo1.jpg' in your project directory to show your photo here.")

st.divider()

# 5. Interactive Secret Button & Message
st.write("### A Special Note 💌")

if st.button("🎁 Tap for your secret birthday message"):
    st.snow()  # Additional celebratory visual effect
    st.success(
        "You mean the world to me! I hope today brings you as much happiness "
        "and smiles as you bring to everyone around you. Enjoy your day!"
    )
