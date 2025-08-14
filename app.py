from flask import Flask, render_template, redirect, url_for, flash
from forms import UserForm
from models import db, User
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret'
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:12345@localhost/users_data'
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    users = User.query.all()
    return render_template('user_list.html', users=users)

@app.route('/create', methods=['GET', 'POST'])
def create():
    form = UserForm()
    if form.validate_on_submit():
        user = User(name=form.name.data, email=form.email.data, password=form.password.data, joined_on=datetime.utcnow())
        db.session.add(user)
        db.session.commit()
        flash('User created successfully')
        return redirect(url_for('index'))
    return render_template('user_form.html', form=form, action='Create')

@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):
    user = User.query.get_or_404(id)
    form = UserForm(obj=user)
    if form.validate_on_submit():
        user.name = form.name.data
        user.email = form.email.data
        user.password = form.password.data
        db.session.commit()
        flash('User updated successfully')
        return redirect(url_for('index'))
    return render_template('user_form.html', form=form, action='Update')

@app.route('/delete/<int:id>')
def delete(id):
    user = User.query.get_or_404(id)
    db.session.delete(user)
    db.session.commit()
    flash('User deleted successfully')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
