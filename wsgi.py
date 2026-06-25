"""WSGI-точка входа для хостинга (PythonAnywhere, Beget, Passenger и т.п.)."""
from app import app as application

if __name__ == "__main__":
    application.run()
