from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def index():
    return render_template("index.html")


@app.route('/TOR', methods=['GET', 'POST'])
def tor():
    if request.method == 'POST':
        name = request.form.get('player_name')
        # делай что хочешь — можно передать имя в шаблон:
        return render_template("index2.html", player=name)
    return render_template("index2.html")


@app.route('/about')
def about():
    return render_template("index3.html")


if __name__ == "__main__":
    app.run(debug=True)
