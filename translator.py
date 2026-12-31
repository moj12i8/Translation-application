#these are the libraries that we will use in this app
import streamlit as st
import translators as ts


st.title("Simple Translator ")
text = st.text_area("Enter text to translate:",key="user_input")

#this function will clear the text area when the user clicks the "Clear" button
def on_click():
    st.session_state.user_input = ""
    
#The user can select the language they want to translate the text into from a dropdown menu
# the user options then store the selected language in a variable called "language"
language = st.selectbox("Choose a language", ["simplified Chinese", "Spanish", "French"])

#this function will check if the user has entered any text to translate and if the text is valid
def check_input(text):
 if text == "":
    st.write("Please enter text to translate.")
 elif text == "1" or text == "2" or text == "3" or text == "4" or text == "5" or text == "6" or text == "7" or text == "8" or text == "9" or text == "0" or text == "!" or text == "@" or text == "#" or text == "$" or text == "%" or text == "^" or text == "&" or text == "*" or text == "(" or text == ")" or text == "-" or text == "_" or text == "=" or text == "+" or text == "[" or text == "]" or text == "{" or text == "}" or text == ";" or text == ":" or text == "'" or text == '"' or text == "," or text == "." or text == "<" or text == ">" or text == "/" or text == "?" :
    st.write("Please enter a valid text to translate.")
  

col1, col2= st.columns(2)
with col1:
    #this button will translate the text to the selected language
    st.button("Translate") 
    if language == "simplified Chinese":
        st.write(ts.translate_text(text, translator="google", from_language="tr", to_language="zh-CN"))
        check_input(text) 
    elif language == "Spanish":
        st.write(ts.translate_text(text, translator="google", from_language="tr", to_language="es"))
        check_input(text)
    elif language == "French":
        st.write(ts.translate_text(text, translator="google", from_language="tr", to_language="fr"))
        check_input(text)
        
with col2:
  st.button("Clear", on_click=on_click)



