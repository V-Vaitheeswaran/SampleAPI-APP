from flask_restful import Resource, fields, marshal_with, abort, reqparse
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

class User(Resource):
    @marshal_with(user_fields)
    def get(self, id):
        user = UserModel.query.filter_by(id=id).first()
        if not user:
            abort(404, message="User not found")
        return user
    
    @marshal_with(user_fields)
    def patch(self, id):
        args = user_args.parse_args()
        user = UserModel.query.filter_by(id=id).first()
        if not user:
            abort(404, message="User not found")
        user.name = args['name']
        user.email = args['email']
        db.session.commit()
        return user
    
    @marshal_with(user_fields)
    def delete(self, id):
        args = user_args.parse_args()
        user = UserModel.query.filter_by(id=id).first()
        if not user:
            abort(404, message="User not found")
        db.session.delete(user)
        db.session.commit()
        users = UserModel.query.all()
        return users