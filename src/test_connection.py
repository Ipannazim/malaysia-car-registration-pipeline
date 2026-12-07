import os
import pyodbc
from dotenv import load_dotenv

load_dotenv()
server = os.getenv("SQL_SERVER", "localhost")

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={server};DATABASE=master;"
    "Trusted_Connection=yes;TrustServerCertificate=yes;"
)
print(conn.cursor().execute("SELECT @@VERSION").fetchone()[0])