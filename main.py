from flask import Flask,render_template,request
from mysql.connector import Error
app = Flask(__name__)

@app.route("/", methods = ["GET","POST"])
def home():
    submission = ""
    if request.method == "POST":
        submission = request.form.get("secret")
        return render_template("index.html",result=submission)
@app.route("/login", methods = ["GET","POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        name = request.form.get("name")
        password = request.form.get("password")
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            query = "INSERT INTO users (email, name, password) VALUES (%s, %s, %s)"
            cursor.execute(query, (email, name, password))
            conn.commit()
            cursor.close()
            conn.close()
            message = f"Saved {name} ({email}) to QuickVault!"
        except Error as e:
            message = f"Database error: {e}"

        return render_template("login.html", result=message)
    if __name__ == "__main__":
        app.run(debug="True")

