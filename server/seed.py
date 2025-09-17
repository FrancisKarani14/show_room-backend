from app import app, db
from models import Car

cars = [
    {"model": "Corolla", "make": "Toyota", "yom": 2018,
        "price": 15000, "available": True},
    {"model": "Civic", "make": "Honda", "yom": 2020,
        "price": 18000, "available": True},
    {"model": "A4", "make": "Audi", "yom": 2019,
        "price": 25000, "available": False},
    {"model": "3 Series", "make": "BMW", "yom": 2021,
        "price": 35000, "available": True},
    {"model": "Camry", "make": "Toyota", "yom": 2017,
        "price": 14000, "available": True},
    {"model": "Accord", "make": "Honda", "yom": 2019,
        "price": 20000, "available": False},
    {"model": "Model 3", "make": "Tesla", "yom": 2022,
        "price": 42000, "available": True},
    {"model": "Elantra", "make": "Hyundai",
        "yom": 2020, "price": 16000, "available": True},
    {"model": "CX-5", "make": "Mazda", "yom": 2018,
        "price": 17000, "available": False},
    {"model": "E-Class", "make": "Mercedes-Benz",
        "yom": 2021, "price": 48000, "available": True},
]
with app.app_context():
    Car.query.delete()
    
    for car in cars:
        new_car=Car(**car)
        db.session.add(new_car)
    db.session.commit()
    print("Database seeded!")


   
 
 