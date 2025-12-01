# -*- coding: utf-8 -*-
from flask import render_template, request, jsonify, redirect, url_for, session
from web.app import app, db

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/schools')
def schools():
    return render_template('schools.html')

@app.route('/accounts')
def accounts():
    return render_template('accounts.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.get_json() if request.is_json else request.form
        # Handle login logic here
        return jsonify({'status': 'success', 'message': 'Login successful'})
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        data = request.get_json() if request.is_json else request.form
        # Handle registration logic here
        return jsonify({'status': 'success', 'message': 'Registration successful'})
    return render_template('register.html')

@app.route('/api/stats')
def get_stats():
    return jsonify({
        'total_schools': 45,
        'total_students': 12500,
        'total_staff': 890,
        'active_users': 3450
    })
