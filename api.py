from flask import Flask
from db import db
from flask_restful import Api,fields,marshal_with,abort
from resources.users import Users
from resources.user import User

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
db.init_app(app)
api = Api(app)

api.add_resource(Users,'/api/users/')
api.add_resource(User,'/api/users/<int:id>')

@app.route('/')
def home():
    return '<h1>Welcome to the API</h1>'

if __name__ == '__main__':
    app.run(debug=True)