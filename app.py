import streamlit as st
import random

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="MindCare – Mental Health Support Bot",
    page_icon="💜",
    layout="centered"
)

# ---------------- CSS ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(180deg, #0b0b14, #120020);
    color: white;
}
.chat-bot {
    background-color: #1a1a2e;
    padding: 14px;
    border-radius: 14px;
    margin-bottom: 8px;
    border-left: 4px solid #9d4edd;
}
.chat-user {
    background-color: #240046;
    padding: 14px;
    border-radius: 14px;
    margin-bottom: 8px;
    text-align: right;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.title("🧠 MindCare")
st.caption("A safe, supportive space to talk 💜")
st.markdown("---")

# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "topic" not in st.session_state:
    st.session_state.topic = None

# ---------------- BIG RESPONSE DATA ----------------
RESPONSES = {
    "greeting": [
        "Hey 💜 I’m really glad you reached out. What’s on your mind?",
        "Hi 🌱 You can talk to me freely here.",
        "Hello 💬 How are you feeling today?"
    ],

    "sad": [
        "I’m really sorry you’re feeling this way 💜 Do you want to talk about what’s been bothering you?",
        "That sounds heavy. I’m here to listen.",
        "It’s okay to feel sad sometimes. You don’t have to go through it alone.",
        "When did this feeling start for you?"
    ],

    "depression": [
        "Thank you for trusting me with this 💜 What’s been weighing on you the most?",
        "That sounds really exhausting emotionally.",
        "Do these feelings come and go, or have they been constant lately?"
    ],

    "stress": [
        "Stress can drain a lot of energy 😔 What’s causing the most pressure right now?",
        "That sounds overwhelming. Is it related to studies, family, or something else?",
        "What part of this stress feels hardest to manage?"
    ],

    "anxiety": [
        "Overthinking can be really tiring 😟 What thoughts keep repeating?",
        "Do you notice this anxiety more at certain times?",
        "What usually helps you calm down, even a little?"
    ],

    "exam": [
        "Exams can feel scary 📚 Which subject worries you the most?",
        "A lot of students feel this pressure — you’re not alone.",
        "Is it fear of failure or lack of preparation that worries you?"
    ],

    "sleep": [
        "Sleep problems can make everything harder 🌙 What usually keeps you awake?",
        "Do you feel tired even after sleeping?",
        "Is your mind very active at night?"
    ],

    "lonely": [
        "Feeling lonely can hurt deeply 💜 Do you feel this even around people?",
        "That sense of isolation is really tough.",
        "When do you feel lonely the most — daytime or night?"
    ],

    "motivation": [
        "Losing motivation can be frustrating 😞 When did this start?",
        "Do you feel emotionally drained or just tired?",
        "What’s one thing that used to excite you before?"
    ],

    "self_doubt": [
        "Self-doubt can be very heavy 💭 What makes you question yourself?",
        "Do you compare yourself a lot with others?",
        "What’s something you wish you could believe about yourself?"
    ],

    "burnout": [
        "Burnout happens when you give too much for too long 🔥",
        "Do you feel mentally tired even when resting?",
        "When was the last time you truly felt relaxed?"
    ],

    "default": [
        "I’m listening 💜 You can tell me more.",
        "That sounds important. Can you explain a bit further?",
        "I’m here with you. Take your time."
    ]
}

# ---------------- BOT LOGIC ----------------
def bot_reply(user_input):
    text = user_input.lower()

    def has(words):
        return any(w in text for w in words)

    if has(["hi", "hello", "hey"]):
        st.session_state.topic = "greeting"
        return random.choice(RESPONSES["greeting"])

    if has(["sad", "down", "unhappy", "low"]):
        st.session_state.topic = "sad"
        return random.choice(RESPONSES["sad"])

    if has(["depressed", "empty", "hopeless"]):
        st.session_state.topic = "depression"
        return random.choice(RESPONSES["depression"])

    if has(["stress", "pressure", "overwhelmed"]):
        st.session_state.topic = "stress"
        return random.choice(RESPONSES["stress"])

    if has(["anxious", "anxiety", "overthink", "nervous"]):
        st.session_state.topic = "anxiety"
        return random.choice(RESPONSES["anxiety"])

    if has(["exam", "test", "marks", "study"]):
        st.session_state.topic = "exam"
        return random.choice(RESPONSES["exam"])

    if has(["sleep", "insomnia", "tired"]):
        st.session_state.topic = "sleep"
        return random.choice(RESPONSES["sleep"])

    if has(["lonely", "alone", "ignored"]):
        st.session_state.topic = "lonely"
        return random.choice(RESPONSES["lonely"])

    if has(["motivation", "lazy", "no energy"]):
        st.session_state.topic = "motivation"
        return random.choice(RESPONSES["motivation"])

    if has(["doubt", "confidence", "worthless"]):
        st.session_state.topic = "self_doubt"
        return random.choice(RESPONSES["self_doubt"])

    if has(["burnout", "exhausted", "drained"]):
        st.session_state.topic = "burnout"
        return random.choice(RESPONSES["burnout"])

    # context follow-up
    if st.session_state.topic in RESPONSES:
        return random.choice(RESPONSES[st.session_state.topic])

    return random.choice(RESPONSES["default"])

# ---------------- CHAT DISPLAY ----------------
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"<div class='chat-user'>{msg['content']}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='chat-bot'>{msg['content']}</div>", unsafe_allow_html=True)

# ---------------- CHAT INPUT ----------------
user_input = st.chat_input("Type your message 💬")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    reply = bot_reply(user_input)

    st.session_state.messages.append(
        {"role": "bot", "content": reply}
    )

    st.rerun()

# ---------------- FOOTER ----------------
st.markdown("---")
st.info("💜 This bot provides emotional support and encourages healthy expression. It does not replace professional help.")
