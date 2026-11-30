"""SAMPLE FILE FOR DEMOS ONLY: deliberately contains bad practices so the review agents have something to find.
Commit it to a branch of your demo repository and open a pull request. Do not use this code in real projects."""
import os
import sqlite3
import subprocess

DB_PASSWORD = "supersecret123"


def get_user(conn, name):
    query = f"SELECT * FROM users WHERE name = '{name}'"
    return conn.execute(query).fetchall()


def run_report(command):
    return subprocess.run(command, shell=True, capture_output=True)


def calculate(expression):
    return eval(expression)


def load(path, cache=[]):
    try:
        data = open(path).read()
    except:
        data = None
    cache.append(data)
    unused_value = 42
    return data
# Webhook synchronization test
