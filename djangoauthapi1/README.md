# Django JWT Authentication API

A Django REST API project implementing secure user authentication using JWT tokens.

## Features

- User Registration
- User Login with JWT
- User Profile API
- Change Password
- Password Reset via Email
- Custom User Model

## Tech Stack

- Django
- Django REST Framework
- Simple JWT
- SQLite

## API Endpoints

| Method | Endpoint | Description |
|------|------|------|
| POST | /api/user/register/ | Register user |
| POST | /api/user/login/ | Login user |
| GET | /api/user/profile/ | Get user profile |
| POST | /api/user/changepassword/ | Change password |
| POST | /api/user/send-reset-password-email/ | Send reset email |
| POST | /api/user/reset-password/<uid>/<token>/ | Reset password |

## Run Project

```bash
python manage.py migrate
python manage.py runserver