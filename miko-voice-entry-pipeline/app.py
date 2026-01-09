import os
import streamlit as st

st.title("Voice Pipeline MVP (no pydub)")

audio_value = st.audio_input("Record")

if audio_value:
    audio_bytes = audio_value.getvalue()
    st.audio(audio_bytes, format="audio/wav")

    os.makedirs("data", exist_ok=True)
    with open("data/audio.wav", "wb") as f:
        f.write(audio_bytes)

    st.success("Saved: data/audio.wav")



