from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename
import pykakasi
import os

app = Flask(__name__)
kakasi = pykakasi.kakasi()

class UserInfo:
    def __init__(self, last_name, first_name, job, gender, message):
        self.last_name = last_name
        self.first_name = first_name
        self.job = job
        self.gender = gender
        self.message = message

@app.route('/signup')
def sign_up():
    return render_template('signup.html')

@app.route('/home', methods=["GET", "POST"])
def home():
    # GETリクエストでデータを取得
    print(request.full_path)
    print(request.method)
    print(request.args)
    user_info = UserInfo(
        last_name=request.args.get('last_name'),
        first_name=request.args.get('first_name'),
        job=request.args.get('job'),
        gender=request.args.get('gender'),
        message=request.args.get('message')
    )
    # POSTの場合
    if request.method == "POST":
        print(request.form)
        user_info = UserInfo(
            last_name=request.form.get('last_name'),
            first_name=request.form.get('first_name'),
            job=request.form.get('job'),
            gender=request.form.get('gender'),
            message=request.form.get('message')
        )

    return render_template('home.html', user_info=user_info)

@app.route('/upload', methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        # ファイルを取り出す
        print(request.files)
        file = request.files.get('file')
        print(file.filename)
        print(type(file))
        # 日本語ファイル名を英語に変換
        japanese_filename = "".join([item['hepburn'] for item in kakasi.convert(file.filename)])
        # ファイル名を安全な形式に変換
        save_filename = secure_filename(japanese_filename)
        # 
        file.save(os.path.join(app.static_folder, save_filename))
        return render_template('uploaded_file.html', file_name=save_filename)
    return render_template('upload.html')


if __name__ == '__main__':
    app.run(debug=True)