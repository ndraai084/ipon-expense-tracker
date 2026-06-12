from flask import Flask, render_template, request, redirect, url_for, session
from services.auth_service import register_user, login_user
from services.transaction_service import get_transactions, add_transaction, delete_transaction
from services.analytics_service import calculate_balance, calculate_total_income, calculate_total_expense, generate_category_pie_chart, generate_monthly_trend_chart
import os
import pandas as pd

app = Flask(__name__)
app.secret_key = "supersecretkey"

@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = login_user(email, password)
        if user:
            session['user'] = user
            return redirect(url_for('dashboard'))
        return render_template('login.html', error='Invalid credentials')
    return render_template('login.html')

@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = register_user(email, password)
        if user:
            return redirect(url_for('login'))
        return render_template('register.html', error='Registration failed')
    return render_template('register.html')

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))

    user = session['user']
    transactions = get_transactions(user['uid'])
    balance = total_income = total_expense = 0
    pie_chart_path = trend_chart_path = None

    if transactions:
        df = pd.DataFrame(transactions)
        balance = calculate_balance(df)
        total_income = calculate_total_income(df)
        total_expense = calculate_total_expense(df)
        pie_chart_path = generate_category_pie_chart(df, output_path="category_pie.png")
        trend_chart_path = generate_monthly_trend_chart(df, output_path="monthly_trend.png")

    return render_template('dashboard.html',
                           user=user,
                           transactions=transactions,
                           balance=balance,
                           total_income=total_income,
                           total_expense=total_expense,
                           pie_chart_path=pie_chart_path,
                           trend_chart_path=trend_chart_path)

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

@app.route('/transactions/add', methods=['POST'])
def add_trans():
    if 'user' not in session:
        return redirect(url_for('login'))
    user = session['user']
    data = {
        'amount': float(request.form['amount']),
        'type': request.form['type'],
        'category': request.form['category'],
        'note': request.form['note'],
        'date': request.form.get('date')
    }
    add_transaction(user['uid'], data)
    return redirect(url_for('dashboard'))

@app.route('/transactions/delete/<trans_id>')
def delete_trans(trans_id):
    if 'user' not in session:
        return redirect(url_for('login'))
    user = session['user']
    delete_transaction(user['uid'], trans_id)
    return redirect(url_for('dashboard'))

if __name__ == "__main__":
    app.run(debug=True)
