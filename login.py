import pymysql
import getpass
from file_complaint import file_complaint 
from view_my_complaints import view_my_complaints
from admin_dashboard import view_all_complaints, update_status


def login_user():
    try:
        conn = pymysql.connect(
            host="localhost",
            user="root",
            password="10Harshi2005",
            database="SSCManagementSys"
        )
        cursor = conn.cursor()

        email = input("📧 Enter your email: ").strip()
        password = getpass.getpass("🔒 Enter your password: ").strip()

        cursor.execute("SELECT * FROM user WHERE Email = %s", (email,))
        user = cursor.fetchone()

        if user:
            stored_password = user[4]  # Assuming password is at index 4
            if password == stored_password:
                print(f"\n👋 Welcome {user[1]}!")
                print(f"🎭 Your role is: {user[5]}")
                return user
            else:
                print("❌ Incorrect password.")
                return None
        else:
            print("❌ User not found.")
            return None

    except pymysql.Error as err:
        print(f"Database error: {err}")
        return None

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
def resident_menu(user):
    print("\n📋 Resident Menu:")
    print("1. File a Complaint")
    print("2. View My Complaints")

    choice = input("Enter choice: ")

    if choice == "1":
        file_complaint(user)
    elif choice == "2":
        view_my_complaints(user)
    else:
        print("❌ Invalid option.")


def admin_menu(user):
    print("\n🛠️ Admin Menu:")
    print("1. View All Complaints")
    print("2. Update Complaint Status")

    choice = input("Enter choice: ")

    if choice == "1":
        view_all_complaints()
    elif choice == "2":
        update_status()
    else:
        print("❌ Invalid option.")

if __name__ == "__main__":
    user = login_user()
    if user:
        role = user[5]  # 'Resident' or 'Admin'

        if role == "Resident":
            # Call resident interface
            resident_menu(user)
        elif role == "Admin":
            # Call admin interface
            admin_menu(user)
