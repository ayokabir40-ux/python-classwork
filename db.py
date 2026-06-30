"""
db.py — Database connection helper for the QR Driver Document Verification System.
"""
import mysql.connector
from mysql.connector import pooling
import os

DB_CONFIG = {
    "host": os.environ.get("DB_HOST", "localhost"),
    "user": os.environ.get("DB_USER", "qruser"),
    "password": os.environ.get("DB_PASSWORD", "qrpass123"),
    "database": os.environ.get("DB_NAME", "qr_driver_system"),
}

_pool = None


def get_pool():
    global _pool
    if _pool is None:
        _pool = pooling.MySQLConnectionPool(
            pool_name="qr_pool",
            pool_size=5,
            **DB_CONFIG
        )
    return _pool


def get_connection():
    return get_pool().get_connection()


def query(sql, params=None, fetchone=False, fetchall=False, commit=False):
    """Run a query and optionally fetch results or commit."""
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(sql, params or ())
        result = None
        if fetchone:
            result = cursor.fetchone()
        elif fetchall:
            result = cursor.fetchall()
        if commit:
            conn.commit()
            result = cursor.lastrowid
        return result
    finally:
        cursor.close()
        conn.close()
