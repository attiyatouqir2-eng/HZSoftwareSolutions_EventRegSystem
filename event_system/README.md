# EventHub – Event Registration System


## Project Overview
**EventHub** is a modern, Django-based **Event Registration System** designed to manage events and user registrations efficiently. Users can browse upcoming events, register for them, and manage their personal registrations. Admins can use the Django admin panel for backend management of events and users.

This project demonstrates full-stack development using Django for the backend, REST APIs for data interaction, and a responsive front-end with HTML, CSS, and JavaScript.

---

## Features
- **User Registration & Login** with JWT authentication
- Browse and view **upcoming events**
- **Register for events** directly from the frontend
- **Profile page** to view and manage user details
- **View my registrations** to track events a user has signed up for
- **Admin Panel** with floating button for easy access
- **Responsive design** with dark mode support
- Consistent styling across pages using CSS

---

## Technologies Used
- **Backend:** Django 6.x, Django REST Framework  
- **Frontend:** HTML, CSS, JavaScript  
- **Authentication:** JWT (JSON Web Token)  
- **Database:** SQLite (default Django database)  
- **Version Control:** Git & GitHub  

---

## User Interface
Homepage: Lists upcoming events with register buttons
Signup/Login pages: Secure forms with validation
Profile Page: Displays user details
My Registered Events: List of events user registered for
Responsive design: Works on mobile & desktop

---

## Admin Panel
Accessible via floating Admin button on the bottom-right
Admin login required (Django superuser)
Allows full CRUD operations on events, users, and registrations

---

## Setup & Installation
1. Clone the repository:
```bashgit clone https://github.com/YourUsername/HZSoftwareSolutions_EventRegSystem.git

2. Navigate to the project folder:
cd HZSoftwareSolutions_EventRegSystem

3. Create a virtual environment:
python -m venv venv

4. ctivate the virtual environment:
Windows:
venv\Scripts\activate

Linux / Mac:
source venv/bin/activate

5. Install dependencies:
pip install -r requirements.txt

6. Apply migrations:
python manage.py migrate

7. Create a superuser (for admin access):
python manage.py createsuperuser

8. Run the development server:
python manage.py runserver

9. Open your browser at:
http://127.0.0.1:8000/index/
