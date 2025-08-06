from flask import Flask, render_template, request, redirect, url_for,flash
from flask_mysqldb import MySQL

app = Flask(__name__)
app.secret_key = 'srmcem'

# ✅ MySQL Configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'root'
app.config['MYSQL_DB'] = 'studentdbs'

mysql = MySQL(app)

# ✅ HTML Form
@app.route('/')
def form():
    return render_template('index.html')

# ✅ Handle Form Submission (no JSON)
@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    age = request.form['Age']
    roll_no = request.form['Roll no']
    branch = request.form['Branch']
    address = request.form['Address']
    gender = request.form['gender']

    cur = mysql.connection.cursor()
    cur.execute("""
        INSERT INTO student (name, age, roll_no, branch, address, gender)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (name, age, roll_no, branch, address, gender))
    mysql.connection.commit()
    cur.close()

    flash('Student information submitted successfully!', 'success')
    return redirect(url_for('form'))

# ✅ Show All Students
@app.route('/students')
def show_students():
    cur = mysql.connection.cursor()
    cur.execute("SELECT name, age, roll_no, branch, address, gender FROM student")
    rows = cur.fetchall()
    cur.close()

    return render_template('students.html', students=rows)

if __name__ == '__main__':
    app.run(debug=True)
