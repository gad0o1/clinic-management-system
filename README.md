# Clinic Management System

A multi-tenant clinic management system built with **Django** that streamlines daily clinic operations through appointment scheduling, patient management, and role-based workflows.

## Features

### Authentication

* Clinic registration
* Secure login/logout
* Role-based access control
* Doctor and Receptionist dashboards

### Patient Management

* Register new patients
* Search existing patients
* Prevent duplicate patient records using phone number
* View patient history

### Appointment & Queue Management

* Schedule appointments
* Live queue shared between doctor and receptionist
* Queue progression managed by the doctor
* Appointment status tracking

### Doctor Dashboard

* View today's queue
* View patient history
* Update appointment status
* Monitor daily workflow

### Receptionist Dashboard

* Register patients
* Book appointments
* Manage today's queue
* Patient lookup

## Tech Stack

* **Backend:** Django
* **Database:** SQLite
* **Frontend:** HTML, CSS, Vanilla js
* **Authentication:** Django Authentication System

## Project Structure

```
clinic-management-system/
│
├── mainapp/         # Dashboards and shared views
├── users/           # Authentication and user management
├── patients/        # Patient records
├── queuing/         # Appointment scheduling and queue management
│
├── manage.py
├── requirements.txt
└── README.md
```


## Getting Started

Clone the repository:

```bash
git clone https://github.com/gad0o1/clinic-management-system.git
cd clinic-management-system
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

Windows:

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run migrations:

```bash
python manage.py migrate
```

Start the development server:

```bash
python manage.py runserver
```

Open:

```
http://127.0.0.1:8000/
```

## Future Improvements

* Electronic medical records (EMR)
* Prescription templates
* WhatsApp integration
* Appointment reminders
* Billing and invoicing

## Author

**A. Gado**

Built as a portfolio project to demonstrate Django development, database design, authentication, and multi-tenant application architecture.
