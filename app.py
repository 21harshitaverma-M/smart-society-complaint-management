from flask import Flask, render_template, request, redirect, session
import pymysql

app = Flask(__name__)
app.secret_key = "supersecret"

def get_db_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="10Harshi2005",
        database="SSCManagementSys"
    )

@app.route('/')
def index():
    return redirect('/login')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email'].strip().lower()
        password = request.form['password'].strip()

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM user WHERE LOWER(Email) = %s", (email,))
        user = cursor.fetchone()
        cursor.close()
        conn.close()

        if user:
            stored_password = user[6]  # Assuming password is at index 6 in your DB
            if password == stored_password:
                session['user_id'] = user[0]
                session['user_name'] = user[1]
                session['role'] = user[5]

                if user[5] == 'Resident':
                    return redirect('/resident/dashboard')
                elif user[5] == 'Admin':
                    return redirect('/admin/dashboard')
            else:
                return render_template('login.html', error='❌ Incorrect password.')
        else:
            return render_template('login.html', error='❌ User not found.')

    return render_template('login.html')


@app.route('/resident/dashboard')
def resident_dashboard():
    if 'user_id' not in session or session['role'] != 'Resident':
        return redirect('/login')
    return render_template('ResidentDashboard.html', name=session['user_name'])


@app.route('/admin/dashboard')
def admin_dashboard():
    if 'user_id' not in session or session['role'] != 'Admin':
        return redirect('/login')
    return render_template('admin_dashboard.html', name=session['user_name'])

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

@app.route('/my-complaints')
def my_complaints():
    if 'user_id' not in session or session['role'] != 'Resident':
        return redirect('/login')

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT c.Complaint_ID, c.Title, c.Description, c.Date_Reported, cs.Status
        FROM complaints c
        JOIN complaint_status cs ON c.Complaint_ID = cs.Complaint_ID
        WHERE c.User_ID = %s
        ORDER BY c.Complaint_ID DESC
    """, (session['user_id'],))

    complaints = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template('my_complaints.html', complaints=complaints)

@app.route('/admin/view-complaints')
def view_all_complaints():
    if 'user_id' not in session or session['role'] != 'Admin':
        return redirect('/login')

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT c.Complaint_ID, u.Name, c.Title, c.Description, c.Date_Reported, cs.Status
        FROM complaints c
        JOIN user u ON c.User_ID = u.User_ID
        JOIN complaint_status cs ON c.Complaint_ID = cs.Complaint_ID
        ORDER BY c.Complaint_ID DESC
    """)

    all_complaints = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template('all_complaints.html', complaints=all_complaints)

@app.route('/admin/update-status', methods=['GET', 'POST'])
def update_status():
    if 'user_id' not in session or session['role'] != 'Admin':
        return redirect('/login')

    message = ""

    if request.method == 'POST':
        complaint_id = request.form['complaint_id']
        new_status = request.form['status']

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE complaint_status
            SET Status = %s, Updated_On = NOW()
            WHERE Complaint_ID = %s
        """, (new_status, complaint_id))
        conn.commit()

        if cursor.rowcount > 0:
            message = "✅ Status updated successfully!"
        else:
            message = "❌ Complaint ID not found."

        cursor.close()
        conn.close()

    return render_template('update_status.html', message=message)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        try:
            name = request.form['name'].strip()
            email = request.form['email'].strip().lower()
            phone = request.form['phone'].strip()
            password = request.form['password'].strip()
            role = request.form['role'].strip()

            print("📩 Received:", name, email, phone, password, role)

            conn = get_db_connection()
            cursor = conn.cursor()
            print("✅ DB Connected")

            cursor.execute("SELECT * FROM user WHERE Email = %s", (email,))
            if cursor.fetchone():
                print("❌ Duplicate Email")
                return render_template("register.html", error="Email already registered.")

            cursor.execute("""
                INSERT INTO user (Name, Email, Phone, Password, role)
                VALUES (%s, %s, %s, %s, %s)
            """, (name, email, phone, password, role))
            conn.commit()
            print("✅ Inserted successfully")

            return render_template("register.html", success="Registered successfully!")

        except Exception as e:
            print("💥 ERROR:", e)
            return render_template("register.html", error="Something went wrong.")

        finally:
            try:
                cursor.close()
                conn.close()
                print("🔒 Connection closed")
            except:
                pass

    return render_template("register.html")


@app.route('/file-complaint', methods=['GET', 'POST'])
def file_complaint():
    if 'user_id' not in session or session['role'] != 'Resident':
        return redirect('/login')

    # Fetch categories for the dropdown
    error_message = None
    categories = []
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT Category_ID, Category_Name FROM categories")
        categories = cursor.fetchall()
        cursor.close()
        conn.close()
    except Exception as e:
        print("Error fetching categories:", e)
        error_message = "Unable to load categories. Please try again later."

    if request.method == 'POST':
        try:
            title = request.form['title']
            description = request.form['description']
            category = request.form['category']
            
            # Convert category to integer if it's not already
            try:
                category_id = int(category)
            except ValueError:
                return render_template('file_complaint.html', 
                                      error="Invalid category selected. Please select a valid category.",
                                      categories=categories)

            conn = get_db_connection()
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO complaints (User_ID, Title, Description, Date_Reported, Category_ID)
                VALUES (%s, %s, %s, NOW(), %s)
            """, (session['user_id'], title, description, category_id))

            # Get the new Complaint_ID
            complaint_id = cursor.lastrowid

            # Add initial status
            cursor.execute("""
                INSERT INTO complaint_status (Complaint_ID, Status)
                VALUES (%s, 'In Progress')
            """, (complaint_id,))

            conn.commit()
            cursor.close()
            conn.close()

            return render_template('file_complaint.html', success="✅ Complaint submitted!", categories=categories)
        
        except Exception as e:
            print("Error submitting complaint:", e)
            return render_template('file_complaint.html', 
                                 error=f"Error submitting complaint: {str(e)}",
                                 categories=categories)

    return render_template('file_complaint.html', categories=categories, error=error_message)


if __name__ == '__main__':
    app.run(debug=True)