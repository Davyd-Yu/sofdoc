from flask import Flask, render_template, request, redirect, url_for
from src.dal.data_access import DataAccessORM
from src.bll.business_logic import BusinessLogic

app = Flask(__name__)

dal = DataAccessORM()
bll = BusinessLogic(dal)

@app.route('/')
def index():
    policies = bll.get_all_policies()
    return render_template('index.html', policies=policies)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        data = {
            'client_name': request.form['client_name'],
            'age': int(request.form['age']),
            'country': request.form['country'],
            'health_status': request.form['health_status'],
            'base_price': float(request.form['base_price'])
        }
        bll.create_policy(data)
        return redirect(url_for('index'))
    return render_template('form.html', action="Додати", policy=None)

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    policy = bll.get_policy(id)
    if request.method == 'POST':
        data = {
            'client_name': request.form['client_name'],
            'age': int(request.form['age']),
            'country': request.form['country'],
            'health_status': request.form['health_status'],
            'base_price': float(request.form['base_price'])
        }
        bll.edit_policy(id, data)
        return redirect(url_for('index'))
    return render_template('form.html', action="Редагувати", policy=policy)

@app.route('/delete/<int:id>')
def delete(id):
    bll.remove_policy(id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)