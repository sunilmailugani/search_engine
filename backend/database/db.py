from mongoengine import connect
def db_connect():
    try:
        connect(host="mongodb://localhost:27017/search_engine")
        print("connected to db")
    except Exception as e:
        print(f"error in db connection: {e}")