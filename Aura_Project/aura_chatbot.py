import streamlit as st
from emotion import detect_emotion
from langchain_community.llms import Ollama
from memory import add_memory, get_memory

llm = Ollama(model="phi3")


st.title("Aura - Context Aware Mental Health AI")

user_input = st.text_input("How are you feeling today?")

if user_input:
    text = user_input.lower()
    # 🚨 Crisis detection first
    crisis_keywords = [
    "give up",
    "giving up",
    "want to die",
    "kill myself",
    "suicide",
    "end my life",
    "no reason to live",
    "tired of living",
    "i can't go on",
    "life is pointless"
]


    

    if any(keyword in text for keyword in crisis_keywords):

        response = """
I'm really sorry that you're feeling this overwhelmed right now. I'm really glad you shared this — you don't have to go through it alone.

If things feel like too much, we can slow down together.  
Can you tell me what's been weighing on you the most lately?

You deserve support, and talking to someone you trust can really help — a friend, family member, or a mental health professional.

If you're in India and need immediate support:
• Kiran Mental Health Helpline: 1800-599-0019
• AASRA: +91-9820466726

I'm here with you. We can take this one step at a time.
"""

        st.write(response)

    else:
        # normal AI flow
        emotion = detect_emotion(user_input)
        context = get_memory()

        prompt = f"""
User emotion: {emotion}

User message: {user_input}

You are a supportive AI mental health assistant.
Respond with empathy, emotional awareness, and care.
Do not sound robotic.
"""

        response = llm.invoke(prompt)

        add_memory(user_input, response)

        st.write(response)

    
