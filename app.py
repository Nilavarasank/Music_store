from flask import Flask, render_template, request, redirect, url_for, session, flash
import mysql.connector

app = Flask(__name__)
app.secret_key = "supersecretkey"  


db = mysql.connector.connect(
    host="localhost",
    user="root",        
    password="",        
    database="musicwonder"
)
cursor = db.cursor(dictionary=True)



@app.route("/")
def home():
    return render_template("index.html") 

@app.route("/shop")
def shop():
    return render_template("product.html")

@app.route("/cart")
def cart():
    return render_template("cart.html")

@app.route("/support", methods=['GET', 'POST'])
def support():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        msg = request.form['message']

        cursor.execute(
    "INSERT INTO support_messages (name, email, message) VALUES (%s, %s, %s)",
    (name, email, msg)
)

        db.commit()

        flash("✅ Support message submitted successfully!", "success")
        return redirect(url_for('support'))
    
    return render_template("support.html")



@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        cursor.execute("SELECT * FROM users WHERE email=%s AND password=%s", (email, password))
        user = cursor.fetchone()

        if user:
            session["user_id"] = user["id"]
            flash("✅ Login successful!", "success")
            return redirect(url_for("home"))
        else:
            flash("❌ Invalid email or password", "danger")

    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        fullname = request.form["fullname"]
        email = request.form["email"]
        password = request.form["password"]

        # check if email exists
        cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
        existing_user = cursor.fetchone()

        if existing_user:
            flash("⚠️ Email already registered!", "warning")
        else:
            cursor.execute(
                "INSERT INTO users (fullname, email, password) VALUES (%s, %s, %s)",
                (fullname, email, password)
            )
            db.commit()
            flash("🎉 Registration successful! Please login.", "success")
            return redirect(url_for("login"))

    return render_template("register.html")

@app.route("/logout")
def logout():
    session.pop("user_id", None)
    flash("👋 Logged out successfully.", "info")
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True, port=5000)
