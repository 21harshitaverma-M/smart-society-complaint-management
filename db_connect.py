import pymysql

# Replace with your MySQL credentials
connection = pymysql.connect(
    host="localhost",
    user="root",
    password="10Harshi2005",  # 🔁 Replace this
    database="SSCManagementSys"  # 🔁 Replace or remove this if not created yet
)

if connection.is_connected():
    print("✅ Connected to MySQL!")

connection.close()
