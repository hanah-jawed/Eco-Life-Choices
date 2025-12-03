import streamlit as st

st.title("🌱 Eco-Friendly Life Choices Game")
st.write("Make choices and see how eco-friendly you are!")

# Initialize the score
if "score" not in st.session_state:
    st.session_state.score = 0
if "question" not in st.session_state:
    st.session_state.question = 0

# Questions and answers
questions = [
    {
        "text": "You need to travel 3 km. What do you choose?",
        "options": {
            "🚶 Walk or 🚴 Bike": 1,
            "🚗 Drive a car": 0
        }
    },
    {
        "text": "You’re thirsty. Choose your drink container:",
        "options": {
            "🥤 Reusable bottle": 1,
            "🧃 Single-use plastic bottle": 0
        }
    },
    {
        "text": "You’re grocery shopping. What bag do you use?",
        "options": {
            "👜 Cloth or reusable bag": 1,
            "🛍️ Disposable plastic bag": 0
        }
    }
]

# Get the current question
q_index = st.session_state.question

if q_index < len(questions):
    q = questions[q_index]

    st.subheader(f"Question {q_index + 1}")
    st.write(q["text"])

    choice = st.radio("Choose one:", list(q["options"].keys()))

    if st.button("Submit"):
        # Update score
        st.session_state.score += q["options"][choice]
        st.session_state.question += 1
        st.experimental_rerun()

else:
    st.success("🎉 You finished the game!")
    st.write(f"🌍 **Your Eco-Score: {st.session_state.score} / {len(questions)}**")

    if st.session_state.score == len(questions):
        st.write("🌟 Amazing! You make very eco-friendly choices.")
    elif st.session_state.score > len(questions)//2:
        st.write("👍 Good job! You're making some great choices.")
    else:
        st.write("🌱 Keep learning — small changes make a big difference!")

    if st.button("Play Again"):
        st.session_state.score = 0
        st.session_state.question = 0
        st.experimental_rerun()
