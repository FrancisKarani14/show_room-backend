from flask_sqlalchemy import SQLAlchemy
from sqlalchemy_serializer import SerializerMixin

db= SQLAlchemy()

class Car(db.Model):
    __tablename__="cars"
    id = db.Column(db.integer, primary_key=True)
    model =db.column(db.string, nullable=False)
    make = db.column(db.string, nullable=False)
    YOM = db.column(db.string, nullable=False)
    price = db.column(db.string, nullable=False)
    Available= db.Column(db.String, default=True)

    def __repr__(self):
        return f"<Car {self.model}, {self.make}, {self.YOM}, {self.price}, {self.Available}>"