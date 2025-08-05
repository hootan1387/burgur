from mongoengine import Document,StringField,EmailField,IntField,BooleanField

class Todo(Document):
    title = StringField(max_length=999,required=True)
    description = StringField(max_length=9000,required=True)
    status = BooleanField(required=True)
    owner_id = StringField(required=True)