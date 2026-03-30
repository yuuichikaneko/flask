from flask import Flask, render_template, request
from wtforms import  StringField, SubmitField, IntegerField
from wtforms.form import Form

app = Flask(__name__)

app.config['SECRET_KEY'] = b'8g\xafT\xc1\xb8\x1d\xd7O\x04"\xdb\x83GS\xe2'

class UserForm(Form):
    name = StringField('名前')
    age = IntegerField('年齢')
    submit = SubmitField('Submit')

@app.route('/', methods=['GET', 'POST'])
def index():
    name = age = ''
    form = UserForm(request.form)
    if request.method == "POST":
        if form.validate():
            name = form.name.data
            age = form.age.data
            form = UserForm()  # フォームをリセット
        else:
            print('入力内容に誤りがあります')
    return render_template('index.html', form=form, name=name, age=age)

if __name__ == '__main__':
    app.run(debug=True)