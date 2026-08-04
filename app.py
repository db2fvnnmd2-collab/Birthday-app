import streamlit as st

# 1. Page Configuration
st.set_page_config(
    page_title="Happy Birthday, Nyamekye Nanny! 🎉",
    page_icon="🎂",
    layout="centered"
)

# 2. Header & Confetti Animation
st.balloons()
st.title("🎂 Happy Birthday, Nyamekye Nanny! 🎉")
st.subheader("Wishing you an incredible day filled with joy, love, and happiness!")

# 3. Audio Player
st.write("🎵 Press play for your birthday soundtrack:")
st.audio("John_Legend_-_All_of_You_(mp3.pm).mp3", format="audio/mp3")

st.divider()

# 4. Photo Display
st.image("5f083b01-4cd5-4f6b-905c-d5f70870e864.jpeg", caption="Celebrating Nyamekye Nanny! ❤️", use_container_width=True)

# 5. Personal Message
st.write("Hope your special day brings you all the blessings, laughter, and pure happiness in the world! 🥳✨")
st.write("I love you Nyamekye Nanny❤️💕😩")
