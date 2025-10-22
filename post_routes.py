import os
from flask import Blueprint, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename
from models import db, Post

post_bp = Blueprint('post', __name__)

UPLOAD_FOLDER = 'uploads'  # Папка для изображений


# Главная страница: список постов
@post_bp.route('/')
def index():
    posts = Post.query.all()  # Получаем все посты из базы
    return render_template('index.html', posts=posts)


# Форма для добавления поста
@post_bp.route('/add', methods=['GET', 'POST'])
def add_post():
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        image = request.files['image']

        if image:
            filename = secure_filename(image.filename)  # Безопасное имя файла
            image_path = os.path.join(UPLOAD_FOLDER, filename)
            image.save(image_path)  # Сохраняем файл

            # Создаём пост и добавляем в базу
            new_post = Post(title=title, content=content, image_filename=filename)
            db.session.add(new_post)
            db.session.commit()

            return redirect(url_for('post.index'))

    return render_template('add_post.html')
