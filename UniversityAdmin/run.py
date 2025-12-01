# -*- coding: utf-8 -*-
"""
University Admin System - Main Application File
"""

import os
import sys
from web.app import app, db
from DB import orm

# Initialize database
with app.app_context():
    db.create_all()
    print("Database initialized successfully!")

if __name__ == '__main__':
    print("=" * 50)
    print("University Admin System")
    print("=" * 50)
    print("\nServer starting...")
    print("Access the application at: http://localhost:5010")
    print("Press CTRL+C to stop the server\n")
    
    app.run(
        host='0.0.0.0',
        port=5010,
        debug=True,
        use_reloader=True
    )
