import sqlite3
import subprocess

def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # Remediated: Parameterized query prevents SQL Injection
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    return cursor.fetchall()

def ping_host(host):
    # Remediated: List arguments without shell=True prevents Command Injection
    subprocess.call(["ping", "-c", "1", host], shell=False)
