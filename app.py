import streamlit as st
import time
import random

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="For Tanya 🌙",
    page_icon="🌙",
    layout="centered"
)

# ---------------- Styling ----------------
st.markdown("""
<style>
body {
    background-color: #0f0c14;
    color: #f5f3f7;
}
.main {
    background: radial-gradient(circle at top, #1a1623, #0f0c14);
    padding: 35px;
    border-radius: 18px;
}
h1, h2, h3 {
    text-align: center;
    font-weight: 300;
}
.soft-box {
    background-color: rgba(255,255,255,0.06);
    padding: 22px;
    border-radius: 14px;
    text-align: center;
    margin-top: 20px;
}
.whisper {
    font-style: italic;
    opacity: 0.85;
}
button {
    background-color: #c89bff !important;
    color: #0f0c14 !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- Content ----------------
st.title("Tanya 🌙")
st.subheader("Slow down. You’re here.")

st.write("")
st.markdown(
    "<div class='whisper'>This isn’t loud. This isn’t rushed. This is just… for you.</div>",
    unsafe_allow_html=True
)

st.write("")

# ---------------- Mood Selector ----------------
mood = st.select_slider(
    "Right now, you feel:",
    options=[
        "Restless",
        "Quiet",
        "A little dangerous",
        "Soft but tired",
        "Curious"
    ]
)

# ---------------- Button ----------------
if st.button("✨ Stay with me for a moment"):
    with st.spinner("…"):
        time.sleep(1.6)

    messages = {
        "Restless": [
            "There’s a tension in you tonight. I can feel it.",
            "You don’t need to calm it. Just let it breathe.",
            "Restless looks good on you."
        ],
        "Quiet": [
            "You’re quiet — not empty. That’s different.",
            "Some people glow louder in silence.",
            "I’d sit with you like this."
        ],
        "A little dangerous": [
            "That edge you carry? It’s intoxicating.",
            "You know exactly what you’re doing.",
            "Not everyone deserves this side of you."
        ],
        "Soft but tired": [
            "You’ve been strong for too long.",
            "Tonight, you don’t have to be.",
            "Let someone hold the quiet for you."
        ],
        "Curious": [
            "Curiosity suits you.",
            "It’s how good things begin.",
            "Don’t rush the discovery."
        ]
    }

    msg = random.choice(messages[mood])

    st.markdown(f"""
    <div class="soft-box">
        <h3>{msg}</h3>
    </div>
    """, unsafe_allow_html=True)

# ---------------- Intimate Reveal ----------------
st.write("")
if st.checkbox("🖤 Read something I won’t say out loud"):
    confessions = [
        "You have a presence that lingers long after you leave.",
        "There’s something about the way you exist — it pulls attention.",
        "You don’t try to be magnetic. That’s why you are.",
        "If tonight had a mood… it would be you."
    ]
    st.markdown(f"""
    <div class="soft-box whisper">
        {random.choice(confessions)}
    </div>
    """, unsafe_allow_html=True)

# ---------------- Closing ----------------
st.write("")
st.write("---")
st.caption("No expectations. No pressure. Just a moment that belongs to you, Tanya. 🌑")
