import streamlit as st

st.title("Translator App")
text = st.text_area("Enter text to translate:",key="user_input")

def on_click():
    st.session_state.user_input = ""

language = st.selectbox(
    "Choose a language",
    ["simplified Chinese", "Spanish", "French"]
)
col1, col2= st.columns(2)
with col1:
    st.button("Translate")
with col2:
  st.button("Clear", on_click=on_click)
 
    