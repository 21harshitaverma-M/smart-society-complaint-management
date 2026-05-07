import pymysql

def view_my_complaints(user):
    try:
        conn = pymysql.connect(
            host="localhost",
            user="root",
            password="10Harshi2005",
            database="SSCManagementSys"
        )
        cursor = conn.cursor()

        query = """
        SELECT c.Complaint_ID, c.Title, c.Description, c.Date_Reported, cs.Status
        FROM complaints c
        JOIN complaint_status cs ON c.Complaint_ID = cs.Complaint_ID
        WHERE c.User_ID = %s
        """
        cursor.execute(query, (user[0],))
        results = cursor.fetchall()

        print("\n📋 Your Complaints:\n")
        if results:
            for row in results:
                print(f"🆔 ID: {row[0]}")
                print(f"📌 Title: {row[1]}")
                print(f"📝 Description: {row[2]}")
                print(f"📅 Date: {row[3]}")
                print(f"📊 Status: {row[4]}")
                print("-" * 40)
        else:
            print("😶 No complaints filed yet.")

    except pymysql.Error as err:
        print("❌ Error:", err)

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
