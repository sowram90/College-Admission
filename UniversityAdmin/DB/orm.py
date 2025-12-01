# -*- coding: utf-8 -*-
from web.app import db
from datetime import datetime

class Account(db.Model):
    __tablename__ = 'accounts'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(255))
    telephone = db.Column(db.String(20), unique=True)
    name = db.Column(db.String(100))
    checkcode = db.Column(db.String(10))
    flag_telephone = db.Column(db.Integer, default=0)
    dtcreate = db.Column(db.DateTime, default=datetime.now)
    source = db.Column(db.String(50))
    
    def __init__(self, username, password, telephone, name, flag_telephone=0, source=None, dtcreate=None):
        self.username = username
        self.password = password
        self.telephone = telephone
        self.name = name
        self.flag_telephone = flag_telephone
        self.source = source
        self.dtcreate = dtcreate or datetime.now()

class School(db.Model):
    __tablename__ = 'schools'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    address = db.Column(db.String(300))
    type_id = db.Column(db.Integer, db.ForeignKey('schooltypes.id'))
    image_url = db.Column(db.String(500))
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.now)

class Schooltype(db.Model):
    __tablename__ = 'schooltypes'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

class Institution(db.Model):
    __tablename__ = 'institutions'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    address = db.Column(db.String(300))
    image_url = db.Column(db.String(500))
    description = db.Column(db.Text)

class Area(db.Model):
    __tablename__ = 'areas'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

class Agespan(db.Model):
    __tablename__ = 'agespans'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    min_age = db.Column(db.Integer)
    max_age = db.Column(db.Integer)

class Feature(db.Model):
    __tablename__ = 'features'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

class Feetype(db.Model):
    __tablename__ = 'feetypes'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

class SchoolFeature(db.Model):
    __tablename__ = 'school_features'
    
    id = db.Column(db.Integer, primary_key=True)
    school_id = db.Column(db.Integer, db.ForeignKey('schools.id'))
    feature_id = db.Column(db.Integer, db.ForeignKey('features.id'))

class InstitutionFeature(db.Model):
    __tablename__ = 'institution_features'
    
    id = db.Column(db.Integer, primary_key=True)
    institution_id = db.Column(db.Integer, db.ForeignKey('institutions.id'))
    feature_id = db.Column(db.Integer, db.ForeignKey('features.id'))

class Bulletin(db.Model):
    __tablename__ = 'bulletins'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(300), nullable=False)
    content = db.Column(db.Text)
    image_url = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.now)

class Advert(db.Model):
    __tablename__ = 'adverts'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(300), nullable=False)
    content = db.Column(db.Text)
    image_url = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.now)

class Terminal(db.Model):
    __tablename__ = 'terminals'
    
    id = db.Column(db.Integer, primary_key=True)
    account_id = db.Column(db.Integer, db.ForeignKey('accounts.id'))
    os = db.Column(db.String(50))
    code = db.Column(db.String(100), unique=True)

class Test(db.Model):
    __tablename__ = 'tests'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100))
    name = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.now)
