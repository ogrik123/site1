import sqlite3

import mysql.connector
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import redirect
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user

app = Flask(__name__)
connection = mysql.connector.connect( host='localhost', user='root', password='88228822', database='test_db' )

cursor = connection.cursor()

app.config['SECRET_KEY'] = '88228822'

login_manager = LoginManager(app)

login_manager.login_view = 'login'

print("SECRET:", app.config.get('SECRET_KEY'))
print("user_loader:", login_manager._user_callback)

class User(UserMixin):
    def __init__(self,id,username,password_hash,email):
        self.id= id
        self.username = username
        self.password_hash = password_hash
        self.email = email

    def set_password(self,password):
        self.password_hash = generate_password_hash(password, method="pbkdf2:sha256")

    def check_password(self,password):
        return check_password_hash(self.password_hash,password)

def close_db(connection=None):
    if connection is not None:
        connection.close()

@app.teardown_appcontext
def close_connection(exception):
    close_db()


@app.route("/blog1")
def blog():
    context = {
    #     "title": "Мой сайт",
    #     "content":"Текст поста"
    "posts":[
        {
            "title":"Первый пост",
            "content":"Содержание первого поста",
            "date": "2026-10-23"
        },
        {
            "title":"второй пост",
            "content": "Содержание второго поста",
            "date": "2026-10-24"
        },
        {
            "title": "третий пост",
            "content": "Содержание третьего поста",
            "date": "2026-10-25"
        }
    ]
    }

    return render_template("blog.html", **context)
@app.route("/ind/")
def index():
    return render_template("index.html")
@app.route("/planet/")
def minecraftindex():
    return render_template("minecraftindex.html")
@app.route("/subnutica/")
def subnaticaindex():
    return render_template("subnuticaindex.html")
@app.route("/bye/")
def bye():
    return "bye"
@app.route("/mark/")
@app.route("/Mark/")
def hello1():
    return "hello Mark"
@app.route("/max/")
@app.route("/Max/")
def hello2():
    return "hello Max"
@app.route("/bob/")
@app.route("/Bob/")
def hello3():
    return "hello Bob"

@app.route("/name/<name>/")
def sayname(name=None):
    if name == None:
        return "enter is locked"
    else:
        return f"hello, {name.title()}"
# @app.route("/<number>/")
# def saynum(number):
#     return f":{number}"
@app.route("/goodday/")
def day():
    return "good day"
@app.route("/")
def blog2():
    # context = {
    # "posts":[
    #     {
    #         "title":"Собаки",
    #         "content":"Хотя коты лучше"
    #     },
    #     {
    #         "title": "Коты",
    #         "content": "Хотя собаки лучше"
    #     },
    #     {
    #         "title": "Собаки или коты?",
    #         "content": "Белки рулят!"
    #     }
    # ]
    #
    # }
    cursor.execute('SELECT * FROM post JOIN user_profile ON post.user_profile = user_profile.id')
    result = cursor.fetchall()
    posts = []
    for post in reversed(result):
        posts.append(
            {"id": post[0],"title": post[1],"content":post[2],"user_profile": post[3],"username":post[5]}
        )
    context = {"posts":posts}
    return render_template("blog2.html",**context)

@app.route("/add_post/", methods=["GET","POST"])
@login_required
def add_post():
    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]
        cursor.execute(
            "INSERT into post (title,content,user_profile) VALUES (%s,%s,%s)",
            (title,content,current_user.id)
        )
        connection.commit()
        return redirect(url_for("blog2"))
    return render_template("form.html")

@app.route("/post/<post_id>")
def post(post_id):
    result = cursor.execute(
        "SELECT * FROM post WHERE id = %s",(post_id,)
    )
    result = cursor.fetchone()
    post_dict = {'id':result[0],'title':result[1],'content':result[2]}
    return render_template("post.html",post=post_dict)

@app.route("/register", methods = ["GET","POST"])
def register():
    if request.method == "POST":
        username = request.form['username']
        password = request.form['password']
        email = request.form['email']
        try:
            cursor.execute('INSERT INTO user_profile (username, password_hash,email) VALUES (%s, %s,%s)',
                           (username, generate_password_hash(password, method="pbkdf2:sha256"),email)
                           )
            connection.commit()
            print("Регистрация завершена успешно!")
            return render_template(url_for('login'))
        except mysql.connector.IntegrityError as e:
            print("111")
            connection.rollback()
            return render_template('register.html',message='username already exists!')
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        print("RAW:", request.get_data())
        print("FORM:", dict(request.form))
        username = request.form['username']
        password = request.form['password']
        email = request.form['email']
        user = cursor.execute(
            'SELECT * FROM user_profile WHERE username = %s', (username,)
        )
        user = cursor.fetchone()
        print("DB ROW:", user)
        if user and User(user[0],user[1],user[2],user[3]).check_password(password):
            login_user(User(user[0],user[1],user[2],user[3]))
            print("AFTER login_user auth =", current_user.is_authenticated,
                  "id =", current_user.get_id())
            return redirect(url_for('blog2'))
        else:
            return render_template('login.html', message = "Invalid username or password")
    return render_template('login.html')

@login_manager.user_loader
def load_user(user_id):
    user = cursor.execute(
        'SELECT * FROM user_profile WHERE id = %s',(user_id,))
    user = cursor.fetchone()
    if user is not None:
        return User(user[0],user[1], user[2], user[3])
    return None








@app.route("/logout")
@login_required
def logout():
    logout_user()
    print("done")
    return redirect(url_for("blog2"))

@app.route("/delete")
@login_required
def delete_post(post_id):
    post = cursor.execute("SELECT * FROM post WHERE id = ?",(post_id,))
    post = cursor.fetchone()
    if post and post[3] == current_user.id:
        cursor.execute('DELETE FROM post WHERE id = ?',(post_id,))
        connection.commit()
        return redirect(url_for('blog2'))
    else:
        return redirect(url_for('blog2'))

def user_is_liking(user_id,post_id):
    like = cursor.execute("SELECT * FROM `like` WHERE user_id = %s AND post_id = %s",(user_id,post_id))
    like = cursor.fetchone()
    return bool(like)

@app.route("/like/<int:post_id>")
@login_required
def like_post(post_id):
    post = cursor.execute("SELECT * FROM `post` WHERE id = %s",(post_id,))
    post = cursor.fetchone()
    if post:
        if user_is_liking(current_user.id,post_id):
            cursor.execute("SELECT * FROM `like` WHERE user_id = %s AND post_id = %s",(current_user.id,post_id))
            connection.commit()
            print("you unliked this post")
        else:
            cursor.execute("INSERT INTO `like` (user_id,post_id) VALUES(%s,%s)",(current_user.id,post_id))
            connection.commit()
            print("you liked this post")
        return redirect(url_for("blog2"))
    return "post not found", 404

print("USER_LOADER FINAL:", login_manager._user_callback)
if __name__ == "__main__":
    app.run()

# тема 44 стр 41
