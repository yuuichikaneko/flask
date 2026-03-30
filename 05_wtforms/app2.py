# いろんなFormの処理
from flask import (
    Flask, render_template, request,session, redirect, url_for
)
from wtforms import Form
from wtforms import (
    StringField, IntegerField, BooleanField, DateField, PasswordField,
    RadioField, SelectField, TextAreaField, SubmitField
)

app = Flask(__name__)

app.config['SECRET_KEY'] = "mykey"

class UsrerForm(Form):
    name = StringField('名前: ')
    age = IntegerField('年齢: ')
    password = PasswordField('パスワード: ')
    birthday = DateField('誕生日: ')
    gender = RadioField('性別: ', choices=[('man', '男性'), ('woman', '女性')])
    major = SelectField('専攻: ', choices=[
        ('bungaku', '文学部'), ('hougaku', '法学部'), ('rigaku', '理学部')
    ])
    cis_japanese = BooleanField('日本人か？')
    message = TextAreaField('メッセージ: ')
    submit = SubmitField('送信')

@app.route('/', methods=["GET", "POST"])
def index():
    form = UsrerForm(request.form)
    if request.method == "POST":
        return redirect(url_for('show_user'))
    return render_template('user_regist.html', form=form)
    
@app.route('/show_user_info', methods=["GET", "POST"])
def show_user():
    # form = UsrerForm(request.form)
    data = {}
    print(request.form)
    # if request.method == "POST" and form.validate():
    #     data['name'] = form.name.data
    #     data['age'] = form.age.data
    return render_template('show_user.html', data=data)

if __name__ == '__main__':
    app.run(debug=True)