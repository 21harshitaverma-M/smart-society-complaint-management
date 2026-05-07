import pymysql

def view_all_complaints():
    try:
        conn = pymysql.connect(
            host="localhost",
            user="root",
            password="10Harshi2005",
            database="SSCManagementSys"
        )
        cursor = conn.cursor()

        query = """
        SELECT c.Complaint_ID, u.Name, c.Title, c.Description, c.Date_Reported, cs.Status
        FROM complaints c
        JOIN user u ON c.User_ID = u.User_ID
        JOIN complaint_status cs ON c.Complaint_ID = cs.Complaint_ID
        ORDER BY c.Complaint_ID DESC
        """
        cursor.execute(query)
        results = cursor.fetchall()

        print("\n📋 All Complaints:")
        for row in results:
            print(f"🆔 ID: {row[0]}")
            print(f"👤 User: {row[1]}")
            print(f"📌 Title: {row[2]}")
            print(f"📝 Description: {row[3]}")
            print(f"📅 Date: {row[4]}")
            print(f"📊 Status: {row[5]}")
            print("-" * 40)

    except pymysql.Error as err:
        print("❌ Error:", err)

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


def update_status():
    try:
        conn = pymysql.connect(
            host="localhost",
            user="root",
            password="10Harshi2005",
            database="SSCManagementSys"
        )
        cursor = conn.cursor()

        complaint_id = input("Enter Complaint ID to update: ")
        new_status = input("New status (In Progress / Resolved): ")

        cursor.execute("""
            UPDATE complaint_status 
            SET Status = %s, Updated_On = NOW() 
            WHERE Complaint_ID = %s
        """, (new_status, complaint_id))

        conn.commit()
        print("✅ Status updated successfully!")

    except pymysql.Error as err:
        print("❌ Error:", err)

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
