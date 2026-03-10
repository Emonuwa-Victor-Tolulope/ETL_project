import psycopg2
from config import DB_CONFIG

"""Connecting to postgres using information from the DB_CONFIG dictionary
(Loaded from .env)
"""
def connection():
    return psycopg2.connect(
        host= DB_CONFIG["host"],
        dbname= DB_CONFIG["name"],
        user= DB_CONFIG["user"],
        password= DB_CONFIG["password"],
        port= DB_CONFIG["port"]
)
