from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return '<h1>Hello, World!</h1>'


@app.route('/hello')
@app.route('/hello2')
def hello():
    return '<h1>hello</h1>'

posts = {
    1: 'First Post',
    2: 'Second Post',
}

@app.route('/post/<int:post_id>/<post_name>')
def show_post(post_id, post_name):
    post = posts.get(post_id)
    return f"{post_id}: {post_name}"

@app.route('/user/<string:user_name>/<int:user_number>/<path:user_path>')
def show_user(user_name, user_number, user_path):
    user_name_number = f"{user_name}: {user_number}({user_path})"
    return f"<h1>{user_name_number}</h1>"

if __name__ == '__main__':
    app.run()
