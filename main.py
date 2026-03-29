import psycopg2

# Connect to existing database (postgres)
connection = psycopg2.connect(
    dbname="userms",
    user="postgres",
    password="sirhid16#",
    host="localhost",
    port="5432",
)

# Create Cursor for database
cursor = connection.cursor()

# Retrieve existing Table
cursor.execute("SELECT * FROM users;")
rows = cursor.fetchall()
for row in rows:
    print(row)

# connection.commit()
# cursor.close()
# connection.close()
