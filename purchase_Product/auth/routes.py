from..database import create_connection

from flask import Blueprint, url_for, redirect, render_template, request, flash,session

auth_bp = Blueprint('auth', __name__, template_folder="templates", static_folder="static", static_url_path="/auth/static")


@auth_bp.route("/", methods=['POST', 'GET'])

def login():
    
    
    if request.method == "POST":
        email = request.form.get('email')
        password = request.form.get('password')
        
        try:
           
            conn = create_connection()
            cursor = conn.cursor()
            
            query = 'SELECT * FROM "user_data" WHERE "Email"=%s AND "Password"=%s'
            cursor.execute(query, (email, password))
            user = cursor.fetchone()
        
        except Exception as e:
            print("Database Error:", e)
            flash("Database Error!", "error")
            user = None
        
        finally:
            cursor.close()
            conn.close()
        
        if user:
            session['userinfo']=user[1]
            return redirect(url_for('purchase.showPurchasePage'))
        else:
            flash("Invalid Credentials...", "error")
            return render_template('login.html')

    return render_template('login.html')

        
 
        
   
        

@auth_bp.route("/signup", methods=['POST', 'GET'])
def signup():

    cursor = None
    conn = None

    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        cat = request.form.get('cat')
        password = request.form.get('password')
        cpassword = request.form.get('cpassword')

        try:
            conn = create_connection()

            cursor = conn.cursor()

            query = 'INSERT INTO "user_data" ("Name","Email","Password","confirm_password","category") VALUES (%s,%s,%s,%s,%s)'

            cursor.execute(query, (name, email, password, cpassword, cat))
            conn.commit()

        except Exception as e:
            print("Error:", e)

        finally:
            if cursor is not None:
                cursor.close()
            if conn is not None:
                conn.close()

    return render_template("signup.html")




