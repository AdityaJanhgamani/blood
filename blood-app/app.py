from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__,template_folder='../templates')

# Initialize the database and table
def init_db():
    conn = sqlite3.connect('blood.db')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS donors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            blood TEXT NOT NULL,
            phone TEXT NOT NULL,
            location TEXT NOT NULL
        )
    ''')
    conn.close()

# Call it once when the app starts
init_db()

# Home Page
@app.route('/')
def home():
    return render_template('index.html')

# Donor Registration
@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        blood = request.form['blood']
        phone = request.form['phone']
        location = request.form['location']

        conn = sqlite3.connect('blood.db')
        cur = conn.cursor()
        cur.execute("INSERT INTO donors (name, blood, phone, location) VALUES (?, ?, ?, ?)",
                    (name, blood, phone, location))
        conn.commit()
        conn.close()

        return redirect('/')
    return render_template('register.html')

# Search blood
@app.route('/search', methods=['GET','POST'])
def search():
    donors = []
    if request.method == 'POST':
        blood = request.form['blood']
        conn = sqlite3.connect('blood.db')
        cur = conn.cursor()
        cur.execute("SELECT * FROM donors WHERE blood=?", (blood,))
        donors = cur.fetchall()
        conn.close()
    return render_template('search.html', donors=donors)

# View all registered donors
@app.route('/donors')
def donors_list():
    conn = sqlite3.connect('blood.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM donors")
    all_donors = cursor.fetchall()
    conn.close()
    return render_template('donors.html', donors=all_donors)

if __name__ == '__main__':
    app.run(debug=True)
