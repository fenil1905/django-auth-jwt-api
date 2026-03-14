#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os  # access environment variables
import sys # system arguments
from dotenv import load_dotenv  # If removed❌ Environment variables like email credentials won't load.

def main():
    load_dotenv()  # load .env file variables
    
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'djangoauthapi1.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
