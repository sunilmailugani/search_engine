import streamlit as st
import requests as req

st.title("query Engine Server")
text = st.text_area("receiver")
upload = st.button("upload")

if upload:
    final = {"Message": text} 
    response = req.post('http://127.0.0.1:5000/query_text', json=final)

    if response:
        st.success("chat saved")
    else:
        st.error("chat not saved")
question=st.text_input("ask me a questiion")
ask=st.button("ask")
if ask:
    final={"text":question}
    response=req.post('http://127.0.0.1:5000/query-answer',json=final)
    if response:
        result=response.json()
        for i,j in enumerate(result["answer"]):
            st.text(i+1)
            st.text(j)
    else:
        st.text("question not recieved")
