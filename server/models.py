from flask_sqlalchemy import SQLAlchemy
from sqlalchemy_serializer import SerializerMixin

db= SQLAlchemy()

class Car(db.Model, SerializerMixin):
    __tablename__="cars"
    id = db.Column(db.Integer, primary_key=True)
    model =db.Column(db.String, nullable=False)
    make = db.Column(db.String, nullable=False)
    yom = db.Column(db.String, nullable=False)
    price = db.Column(db.String, nullable=False)
    available= db.Column(db.String, default=True)

    def __repr__(self):
        return f"<Car {self.model}, {self.make}, {self.yom}, {self.price}, {self.available}>"