from flask import Flask, render_template, request, redirect
from flask_mysqldb import MySQL

app = Flask(__name__)

# Database connection
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'manu'
app.config['MYSQL_DB'] = 'student_tasks'

mysql = MySQL(app)

# Home page
@app.route('/')
def home():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM tasks")
    tasks = cur.fetchall()
    return render_template('index.html', tasks=tasks)

# Add task
@app.route('/add', methods=['POST'])
def add_task():
    title = request.form['title']

    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO tasks(title, status) VALUES(%s, %s)", (title, 'Pending'))
    mysql.connection.commit()

    return redirect('/')
    # Delete task
@app.route('/delete/<int:id>')
def delete_task(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM tasks WHERE id=%s", [id])
    mysql.connection.commit()

    return redirect('/')

# Complete task
@app.route('/complete/<int:id>')
def complete_task(id):
    cur = mysql.connection.cursor()
    cur.execute("UPDATE tasks SET status='Completed' WHERE id=%s", [id])
    mysql.connection.commit()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)