from flask import Flask, render_template, request, redirect, session
import bcrypt
import os
from dotenv import load_dotenv
from db import insert_user, get_user_by_username, insert_expense, get_expense_by_username
# from gemini_utils import categorize_expense
from langchain_categorizer import categorize_expense

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev_secret")

@app.route('/')
def home():
    return redirect('/login')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        existing_user = get_user_by_username(username)
        if existing_user:
            return render_template('register.html', error="Username already taken.")

        hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        insert_user(username, hashed_password)
        return redirect('/login')
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = get_user_by_username(username)
        if user:
            hashed = user['password'].encode('utf-8')
            if bcrypt.checkpw(password.encode('utf-8'), hashed):
                session['user'] = username
                return redirect('/dashboard')
            else:
                return render_template('login.html', error="Incorrect password.")
        else:
            return render_template('login.html', error="User not found.")
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'user' in session:
        expenses = get_expense_by_username(session['user'])
        return render_template('dashboard.html', username=session['user'], expenses=expenses)
    else:
        return redirect('/login')

@app.route('/add-expense', methods=['GET', 'POST'])
def add_expense():
    if 'user' not in session:
        return redirect('/login')
    if request.method == 'POST':
        amount = request.form['amount']
        description = request.form['description']
        date = request.form['date']
        category = categorize_expense(description)
        print(f"Categorized as: {category}")
        insert_expense(session['user'], amount, description, date,category)
        return redirect('/dashboard')
    return render_template('expense_form.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')

if __name__ == '__main__':
    app.run(debug=True)
