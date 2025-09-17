from flask import Flask, make_response, request
from flask_migrate import Migrate
from flask_restful import Api, Resource
from models import db, Car


app = Flask(__name__)
api = Api(app)
db.init_app(app)
migrate = Migrate(app, db)

app.config["SQLALCHEMY_DATABASE_URI"]= "sqlite:///showroom.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False

