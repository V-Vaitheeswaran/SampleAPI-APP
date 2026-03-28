from api import app
from db import db
import model

with app.app_context():
    db.create_all()
    print("Creation of DB - completed")