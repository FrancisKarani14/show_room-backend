from flask import Flask, make_response, request, jsonify
from flask_migrate import Migrate
from flask_restful import Api, Resource
from models import db, Car


app = Flask(__name__)
api = Api(app)


app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///showroom.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False

db.init_app(app)
migrate = Migrate(app, db)

class view_cars(Resource):
    def get(self):
        all_cars = [car.to_dict() for car in Car.query.all()]
        response = make_response(
            jsonify(all_cars),
            200
        )
        return response
    def post(self):
        data = request.get_json()
        new_car=Car(model=data["model"], make=data["make"], yom=data["yom"], price=data["price"], available=data["available"])

        db.session.add(new_car)
        db.session.commit()
        return make_response({"msg": "Car created successfully"}, 201)

api.add_resource(view_cars, "/cars")

class Update_delete_cars(Resource):
    def put(self, id):
        car=Car.query.get_or_404(id)
        # if not car:
        #     return make_response({"msg":"car not found"},404)
        data=request.get_json()
        car.model=data["model"]
        car.make=data["make"]
        car.yom=data["yom"]
        car.price=data["price"]
        car.available=data["available"]

        # db.session.add(car)
        db.session.commit()
        return make_response({"msg":"Car updated successfully"}, 200)
    
    def delete(self, id):
        car =Car.query.filter_by(id=id).first()
        if not car:
            return make_response({"msg":"car not found"}, 404)
        db.session.delete(car)
        db.session.commit()
        return make_response({"msg": "Car deleted successfully"}, 204)

api.add_resource(Update_delete_cars,"/cars/<int:id>")
    



if __name__=="__main__":
    app.run(debug=True, port=5555)

