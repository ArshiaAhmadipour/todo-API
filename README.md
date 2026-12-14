# Django Todo App

A very simple and educational task and step tracker built with Django. Mark a task as complete and all its steps auto-complete. Mark all steps as complete and the task auto-completes.

## Features

- Create, view, and manage tasks
- Add multiple steps to each task
- Bi-directional completion logic:
  - Complete a task → all steps become complete
  - Complete all steps → task becomes complete
- Admin panel for managing data

## Setup

```bash
# Clone the repo

# Create and activate virtual environment
python -m venv env
source env/bin/activate  # Linux/Mac
# env\Scripts\activate   # Windows

# Install dependencies
pip install -r requirement.txt

# Run migrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

# Start server
python manage.py runserver
