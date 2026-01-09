import os
import streamlit as st
from audiorecorder import audiorecorder

st.set_page_config(page_title="Audio Recorder MVP", layout="centered")
st.title("Audio Recorder MVP")

audio = audiorecorder("Start recording", "Stop recording")

if len(audio) > 0:
    st.audio(audio.export().read())
    os.makedirs("data", exist_ok=True)
    audio.export("data/audio.wav", format="wav")
    st.success("Saved: data/audio.wav")


