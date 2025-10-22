from flask import Flask, render_template

app = Flask(__name__, template_folder='../templates')


@app.route('/')
def kolbaska():
    return render_template("flask3.html")


if __name__ == "__main__":
    app.run(debug=True)

""" это когда файл с html кодом находится не в папке с основным кодом,
то можно написать template_folder='../templates' - и все заработает"""
