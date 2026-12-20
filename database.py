
import streamlit as st
import pandas as pd


def get_connection():
    """Connect to the PostgreSQL database."""
    return st.connection("postgresql", type="sql")


def run_query(query):
    """Execute a SQL query and return the results."""
    connection = get_connection()
    return connection.query(query, ttl=0)


def test_connection():
    """Test whether PostgreSQL is accessible."""
    try:
        result = run_query("SELECT current_database() AS database_name;")
        return True, result
    except Exception as error:
        return False, str(error)
