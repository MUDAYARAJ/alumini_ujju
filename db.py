import psycopg2

conn = psycopg2.connect(
    dbname="alumini",
    user="postgres",
    password="udaya@26",
    host="localhost",
    port="5432"
)

def get_cursor():
    return conn.cursor()
