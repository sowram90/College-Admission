# University Admin System

A comprehensive web application for managing schools, accounts, and institutional data using Flask and SQLAlchemy.

## Features

- **Dashboard**: View key statistics and system overview
- **School Management**: Add, edit, and delete schools with detailed information
- **Account Management**: Manage user accounts with verification codes
- **User Authentication**: Login and registration system
- **Responsive Design**: Mobile-friendly interface
- **RESTful API**: Built-in API endpoints for data management
- **Database Management**: SQLite database with ORM

## Project Structure

```
UniversityAdmin/
├── web/
│   ├── app.py           # Flask application setup
│   └── views.py         # Route handlers
├── DB/
│   └── orm.py           # Database models
├── Logic/
│   ├── logic.py         # Business logic
│   └── restful.py       # REST API constants
├── Utils/
│   ├── Util.py          # Utility functions
│   └── ProtocolItem.py  # Protocol constants
├── templates/           # HTML templates
│   ├── base.html        # Base template
│   ├── index.html       # Home page
│   ├── dashboard.html   # Dashboard
│   ├── schools.html     # Schools management
│   ├── accounts.html    # Accounts management
│   ├── login.html       # Login page
│   └── register.html    # Registration page
├── static/
│   ├── css/
│   │   └── style.css    # Stylesheets
│   └── js/
│       ├── main.js      # Main JavaScript
│       ├── schools.js   # Schools management JS
│       └── accounts.js  # Accounts management JS
├── run.py               # Application entry point
└── requirements.txt     # Python dependencies
```

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup Steps

1. **Navigate to the project directory**:
   ```bash
   cd c:\Users\SOWRA\Desktop\UniversityAdmin
   ```

2. **Create a virtual environment (optional but recommended)**:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   python run.py
   ```

5. **Access the application**:
   Open your browser and navigate to: `http://localhost:5010`

## Usage

### Home Page
- View overview of the system
- Quick links to major sections
- Feature highlights

### Dashboard
- View system statistics (total schools, students, staff, active users)
- Recent activity log
- Quick action buttons

### Schools Management
- Add new schools with details (name, type, address, description)
- Search schools by name
- Filter schools by type
- Edit or delete school records

### Accounts Management
- Create new user accounts
- Manage account information
- Search accounts by username or name
- Filter by account status
- View account details

### Authentication
- User registration with email verification
- Secure login with username/password
- Remember me functionality
- Password recovery option

## Database Models

### Account
- Username, password, telephone
- Name, verification code
- Account creation timestamp
- Source information

### School
- School name and type
- Address and description
- Associated image/icon
- Creation timestamp

### Other Models
- Institution
- Area
- Agespan
- Feature
- Feetype
- Bulletin
- Advert
- Terminal
- Test

## API Endpoints

### Statistics
- `GET /api/stats` - Get system statistics

### Authentication
- `POST /login` - User login
- `POST /register` - User registration

### Pages
- `GET /` - Home page
- `GET /dashboard` - Dashboard
- `GET /schools` - Schools management
- `GET /accounts` - Accounts management

## Customization

### Colors
Edit `static/css/style.css` to customize:
- Primary color: `--primary-color: #2c3e50`
- Secondary color: `--secondary-color: #3498db`
- Success color: `--success-color: #27ae60`
- Danger color: `--danger-color: #e74c3c`

### Email/SMS Integration
Edit `Utils/Util.py` to integrate:
- Email service for notifications
- SMS service for verification codes
- Push notification service

## Troubleshooting

### Python not found
- Ensure Python is installed and added to PATH
- Try using `python3` instead of `python`

### Port already in use
- Change the port in `run.py`: `app.run(port=5011)`
- Or kill the process using port 5010

### Database errors
- Delete `instance/university.db` to reset the database
- Database will be recreated on next run

## Development

### Adding new routes
Edit `web/views.py` to add new routes:
```python
@app.route('/new-page')
def new_page():
    return render_template('new-page.html')
```

### Adding new database models
Edit `DB/orm.py` to add new models:
```python
class NewModel(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    # Add columns here
```

### Styling pages
- CSS is in `static/css/style.css`
- HTML templates are in `templates/`

## License

This project is created as a university admin management system.

## Support

For issues or questions, check:
1. The troubleshooting section above
2. Flask documentation: https://flask.palletsprojects.com/
3. SQLAlchemy documentation: https://www.sqlalchemy.org/

---

**Version**: 1.0.0  
**Created**: 2025  
**Framework**: Flask 2.3.0
