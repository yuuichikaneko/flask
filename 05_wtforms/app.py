from flask import Flask, render_template, request
from wtforms import  StringField, SubmitField, IntegerField
from wtforms.form import Form


app = Flask(__name__)

app.config['SECRET_KEY'] = b' F\xa9\x98\x0b\x14l\xac\xff\x0e\xb6K|\x83\xecL'

class UserForm(Form):
    name = StringField('名前')
    age = IntegerField('年齢')
    submit = SubmitField('Submit')

@app.route('/', methods=["GET", "POST"])
def index():
    name = age = ''
    form = UserForm(request.form) # フォームクラスのインスタンスを作成
    if request.method == "POST":
        if form.validate(): # フォームのバリデーションを行う
            name = form.name.data
            age = form.age.data
            form = UserForm() # フォームをリセット
        else:
            print('入力内容に誤りがあります') # バリデーションエラーを表示
    return render_template('index.html', form=form, name=name, age=age)
    

if __name__ == '__main__':
    app.run(debug=True)