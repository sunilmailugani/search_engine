import streamlit as st
import requests as req

st.title("Chat Engine Server")
text = st.text_area("receiver")
upload = st.button("upload")

if upload:
    final = {"Message": text} 
    response = req.post('http://127.0.0.1:5000/chat_text', json=final)

    if response:
        st.success("chat saved")
    else:
        st.error("chat not saved")
user_question=st.text_input("how can i help you?")
click=st.button("ask")
if click:
    question={"question":user_question}
    response=req.post('http://127.0.0.1:5000/chat-answer', json=question)
    result=response.json()
    st.text(result["answer"])
