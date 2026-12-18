from flask import Flask, request, redirect, send_file
import pyodbc

app = Flask(__name__)

# SQL Server connection details
server = 'G-NTTF0824013\GNTTF0824013'  # e.g., 'localhost\\SQLEXPRESS'
database = 'register'
username = 'sa'
password = 'P@ssw0rd'
driver = '{ODBC Driver 17 for SQL Server}'  # or another version you have installed

def get_db_connection():
    conn_str = f'DRIVER={driver};SERVER={server};DATABASE={database};UID={username};PWD={password}'
    return pyodbc.connect(conn_str)

@app.route('/')
def form():
    return send_file('2.html')  # Serves the HTML file directly

@app.route('/submit', methods=['POST'])
def submit():
    data = (
        request.form['fullname'],
        request.form['rollnumber'],
        request.form['dob'],
        request.form['email'],
        request.form['phone'],
        request.form['department']
    )

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO Students (FullName, RollNumber, DOB, Email, Phone, Department)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', data)
    conn.commit()
    conn.close()

    return '''
    <html>
        <head><title>Success</title></head>
        <body>
            <h2>Form submitted successfully!</h2>
            <a href="/">Go back to form</a>
        </body>
    </html>
    '''


if __name__ == '__main__':
    app.run(debug=True)
