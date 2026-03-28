from flask_restful import Resource, reqparse,fields, marshal_with, abort
from model import UserModel
from db import db

user_args = reqparse.RequestParser()
user_args.add_argument('name', type=str, required=True,help="Name of the user is required")
user_args.add_argument('email', type=str, required=True,help="Email of the user is required")

user_fields = {
    "id": fields.Integer,
    "name": fields.String,
    "email": fields.String
}

class Users(Resource): 
    @marshal_with(user_fields)
    def get(self):
        users = UserModel.query.all()
        return users
    @marshal_with(user_fields)
    def post(self):
        args = user_args.parse_args()
        user = UserModel(name=args['name'], email=args['email'])
        db.session.add(user)
        db.session.commit()
        users = UserModel.query.all()
        return users, 201
    
