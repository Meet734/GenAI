import streamlit as st
import speech_recognition as sr
from langchain_community.chat_models import ChatOllama

# Initialize Llama Model
model = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

st.title("🎤 Voice Requirement Extraction System")

st.write("Click Record and speak your requirements.")

recognizer = sr.Recognizer()

if "transcript" not in st.session_state:
    st.session_state["transcript"] = ""

# Record Button
if st.button("Start Recording"):
    with sr.Microphone() as source:
        st.info("Recording... Speak now")
        audio = recognizer.listen(source)

    try:
        transcript = recognizer.recognize_google(audio)
        st.success("Recording completed")

        st.session_state["transcript"] = transcript

    except:
        st.error("Could not understand audio")

# Show Transcript
if st.session_state["transcript"] != "":
    st.subheader("Transcript")
    st.write(st.session_state["transcript"])

# Extract Requirements Button
if st.session_state["transcript"] != "":
    if st.button("Extract Requirements"):

        prompt = f"""
Extract software requirements from the following text.

Format:

Functional Requirements:
1.
2.

Non Functional Requirements:
1.
2.

Text:
{st.session_state["transcript"]}
"""

        response = model.invoke(prompt)

        st.subheader("Extracted Requirements")
        st.write(response.content)
