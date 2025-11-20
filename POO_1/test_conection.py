from sqlalchemy import create_engine, text
from urllib.parse import quote_plus

# Codificar la cadena ODBC para Windows Authentication
cadena_odbc = quote_plus(
    "DRIVER={ODBC Driver 17 for SQL Server};SERVER=CORAL;DATABASE=BEC;Trusted_Connection=yes"
)

# Crear el engine con SQLAlchemy
engine = create_engine(f"mssql+pyodbc:///?odbc_connect={cadena_odbc}")

# Probar la conexión con una consulta simple
try:
    with engine.connect() as conn:
        result = conn.execute(text('SELECT @@VERSION'))
        print("✅ Conexión exitosa:", result.scalar())
except Exception as e:
    print("❌ Error de conexión:", e)
    
    
import pyodbc

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=BEC;"
    "Trusted_Connection=yes;"
)
print("Conexión exitosa")