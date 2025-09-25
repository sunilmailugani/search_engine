from flask import Flask,request,jsonify
from database.db import db_connect
from models.query_engine import query_engine as Query
from models.chat_engine import chat_engine as Chat
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


db_connect()
app=Flask(__name__)

@app.route('/query_text',methods=['POSt'])
def query_text():   
    try:
        data=request.get_json()
        if data:
            response=Query(text=data["Message"]).save()
            if response:
                return {"status":"success","message":"Query saved"}
            else:
                return {"status":"fail","message":"Query not saved"}        
        else:
            return {"status":"fail","message":"No data received"}
    except Exception as e:
        return {"status":"fail","message":f"Error: {e}"}
@app.route('/chat_text',methods=["post"])
def chat_text():
    try:
        data=request.get_json()
        if data:
            response=Chat(text=data["Message"]).save()
            if response:
                return {"status":"success","message":"Chat saved"}
            else:
                return {"status":"fail","message":"Chat not saved"}
        else:
            return {"status":"fail","message":"No data received"}
    except Exception as e:
        return {"status":"fail","message":f"Error: {e}"}
    
@app.route('/chat-answer',methods=["get","post"])
def ask():
    question=request.get_json()
    query=question["question"]
    data=Chat.objects()
    documents=[]
    for i in data:
        documents.append(i["text"])
    vectorizer=TfidfVectorizer()
    vectors=vectorizer.fit_transform(documents+[query])
    similarity=cosine_similarity(vectors[-1],vectors[:-1])
    best_match=similarity.argmax()
    best_answer=documents[best_match]
    return jsonify({"answer":best_answer})

@app.route('/query-answer',methods=["post"])
def ask_query():
    question=request.get_json()
    query=question["text"]
    data=Query.objects()
    documents=[]
    for i in data:
        documents.append(i["text"])
    vectorizer=TfidfVectorizer()
    vectors=vectorizer.fit_transform(documents+[query])
    similarity=cosine_similarity(vectors[-1],vectors[:-1])
    ranked_indexes=np.argsort(similarity[0])[::-1]
    final=[]
    for i in ranked_indexes:
        final.append(documents[i])
    return jsonify({"answer":final})


    
app.run(debug=True)