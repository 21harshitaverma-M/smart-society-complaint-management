# SocietySync

A comprehensive society management complaint system built with Flask and MySQL.

## Project Structure

```
SocietySync/
├── app/
│   ├── app.py                 # Main Flask application
│   ├── db_connect.py          # Database connection utilities
│   ├── login.py               # Login functionality
│   ├── file_complaint.py      # Complaint filing logic
│   ├── admin_dashboard.py     # Admin dashboard functions
│   └── view_my_complaints.py  # User complaint viewing
│
├── templates/                  # HTML templates
│   ├── login.html
│   ├── register.html
│   ├── admin_dashboard.html
│   ├── ResidentDashboard.html
│   ├── file_complaint.html
│   ├── my_complaints.html
│   ├── all_complaints.html
│   └── update_status.html
│
├── static/                     # Static assets (CSS, JS, images)
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Features

- **User Authentication**: Login and registration system
- **Complaint Management**: File and track complaints
- **Admin Dashboard**: View and manage all complaints
- **Role-based Access**: Separate interfaces for residents and admins
- **Status Tracking**: Real-time complaint status updates

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Database Setup

1. Install MySQL server
2. Create a database named `SSCManagementSys`
3. Update the database credentials in the application files:
   - Host: localhost
   - User: root
   - Password: Your MySQL password
   - Database: SSCManagementSys

## Usage

1. Run the Flask application:
   ```bash
   python app/app.py
   ```
2. Open your browser and navigate to `http://localhost:5000`
3. Register as a new user or login with existing credentials

## User Roles

- **Resident**: Can file complaints and view their own complaints
- **Admin**: Can view all complaints and update their status

## Dependencies

- Flask 2.3.3
- PyMySQL 1.1.0
- mysql-connector-python 8.1.0

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is licensed under the MIT License.
