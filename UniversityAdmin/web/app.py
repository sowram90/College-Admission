# -*- coding: utf-8 -*-
from flask import Flask
from flask_restful import Api
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__, template_folder='../templates', static_folder='../static')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///university.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your-secret-key-here'

api = Api(app)
db = SQLAlchemy(app)

from web.views import *

@app.context_processor
def inject_user():
    return {}

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
