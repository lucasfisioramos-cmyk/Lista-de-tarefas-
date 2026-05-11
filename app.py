from flask import Flask, render_template, request, redirect, url_for
import pymysql

app = Flask(__name__)

def get_connection():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='1234',
        database='tasks',
        cursorclass=pymysql.cursors.Cursor
    )

@app.route('/')
def index():
    conexao = get_connection()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    cursor.close()
    conexao.close()

    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    description = request.form['description']
    due_date = request.form['due_date']

    conexao = get_connection()
    cursor = conexao.cursor()

    cursor.execute(
        "INSERT INTO tasks (description, due_date) VALUES (%s, %s)",
        (description, due_date)
    )

    conexao.commit()
    cursor.close()
    conexao.close()

    return redirect(url_for('index'))

@app.route('/update/<int:task_id>', methods=['POST'])
def update_task(task_id):
    description = request.form['description']
    due_date = request.form['due_date']
    status = request.form['status']

    conexao = get_connection()
    cursor = conexao.cursor()

    cursor.execute(
        "UPDATE tasks SET description=%s, due_date=%s, status=%s WHERE id=%s",
        (description, due_date, status, task_id)
    )

    conexao.commit()
    cursor.close()
    conexao.close()

    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    conexao = get_connection()
    cursor = conexao.cursor()

    cursor.execute("DELETE FROM tasks WHERE id=%s", (task_id,))

    conexao.commit()
    cursor.close()
    conexao.close()

    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)