import os
import sqlite3
from flask import Flask, render_template, redirect, url_for, request, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename

# Настройки Flask
app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecretkey'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['UPLOAD_FOLDER'] = 'static/uploads'

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'


# 📌 Модель пользователя
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)
    images = db.relationship('Image', backref='user', lazy=True)


# 📌 Модель загруженных изображений
class Image(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(300), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# 📌 Главная страница
@app.route('/')
def index():
    images = Image.query.all()
    return render_template('index.html', images=images)


# 📌 Регистрация
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        hashed_password = generate_password_hash(password, method='sha256')

        user = User.query.filter_by(username=username).first()
        if user:
            flash("Этот логин уже занят!", "danger")
        else:
            new_user = User(username=username, password=hashed_password)
            db.session.add(new_user)
            db.session.commit()
            flash("Регистрация успешна! Войдите в аккаунт.", "success")
            return redirect(url_for('login'))

    return render_template('login.html', action="register")


# 📌 Логин
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('profile'))
        else:
            flash("Неправильные данные!", "danger")

    return render_template('login.html', action="login")


# 📌 Выход
@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))


# 📌 Профиль пользователя + загрузка фото
@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('Файл не выбран!', 'danger')
            return redirect(url_for('profile'))

        file = request.files['file']
        if file.filename == '':
            flash('Файл не выбран!', 'danger')
            return redirect(url_for('profile'))

        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)

        new_image = Image(filename=filename, user_id=current_user.id)
        db.session.add(new_image)
        db.session.commit()
        flash("Фото успешно загружено!", "success")

    user_images = Image.query.filter_by(user_id=current_user.id).all()
    return render_template('profile.html', user_images=user_images)


# 📌 Удаление фото
@app.route('/delete/<int:image_id>')
@login_required
def delete_image(image_id):
    image = Image.query.get(image_id)
    if image and image.user_id == current_user.id:
        os.remove(os.path.join(app.config['UPLOAD_FOLDER'], image.filename))
        db.session.delete(image)
        db.session.commit()
        flash("Фото удалено!", "success")

    return redirect(url_for('profile'))


# 📌 Запуск приложения
if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Создаём таблицы
    app.run(debug=True)
