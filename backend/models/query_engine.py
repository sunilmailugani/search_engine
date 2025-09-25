from mongoengine import Document, StringField
class query_engine(Document):
    text= StringField()