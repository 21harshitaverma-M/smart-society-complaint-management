import pymysql
from datetime import date

def file_complaint(user):
    try:
        conn = pymysql.connect(
            host="localhost",
            user="root",
            password="10Harshi2005",
            database="SSCManagementSys"
        )
        cursor = conn.cursor()

        print("\n📝 File a Complaint")
        print("Choose Category:")
        print("1. Infrastructure")
        print("2. Security")
        print("3. Service")

        category_id = int(input("Enter category number: "))
        title = input("Enter complaint title: ")
        desc = input("Enter complaint description: ")

        # Insert into general complaints table
        query = """
        INSERT INTO complaints (Title, Description, Date_Reported, User_ID, Category_ID, Status, Assigned_To)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        values = (title, desc, date.today(), user[0], category_id, "Open", 2)
        cursor.execute(query, values)
        complaint_id = cursor.lastrowid

        # Insert into category-specific table
        if category_id == 1:
            infra_type = input("Infrastructure Type: ")
            urgency = input("Urgency Level (High/Medium/Low): ")
            team = input("Maintenance Team: ")
            location = input("Location: ")
            repair_time = input("Expected Repair Time (in days): ")

            cursor.execute("""
                INSERT INTO infrastructure_complaint 
                (Complaint_ID, Infrastructure_Type, Urgency_Level, Maintenance_Team, Location, Repair_Time)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (complaint_id, infra_type, urgency, team, location, repair_time))

        elif category_id == 2:
            severity = input("Severity Level (High/Medium/Low): ")
            reported_to = "Security Team"
            incident_location = input("Incident Location: ")
            incident_time = input("Incident Time (YYYY-MM-DD HH:MM:SS): ")

            cursor.execute("""
                INSERT INTO security_complaint
                (Complaint_ID, Severity_Level, Reported_By, Reported_To, Incident_Location, Incident_Time)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (complaint_id, severity, user[1], reported_to, incident_location, incident_time))

        elif category_id == 3:
            service_type = input("Service Type: ")
            provider = input("Service Provider: ")
            resolution_time = input("Expected Resolution Time (in days): ")

            cursor.execute("""
                INSERT INTO service_complaint
                (Complaint_ID, Service_Type, Service_Provider, Resolution_Time)
                VALUES (%s, %s, %s, %s)
            """, (complaint_id, service_type, provider, resolution_time))

        conn.commit()
        print("\n✅ Complaint successfully filed!")

    except pymysql.Error as err:
        print("❌ Error:", err)

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
