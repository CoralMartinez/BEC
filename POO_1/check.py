print("¡Python funciona!")
import sqlite3
print("SQLite disponible")
try:
    import flask
    print("Flask disponible")
except ImportError:
    print("Flask no disponible")
try:
    import flask_sqlalchemy
    print("Flask-SQLAlchemy disponible")
except ImportError:
    print("Flask-SQLAlchemy no disponible")
