from flask import Flask, render_template,redirect, url_for

app = Flask(__name__)

class UserInfo:

    def __init__(self, member, name, age, gender, major, picture_path):
        self.member = member
        self.name = name
        self.age = age
        self.gender = gender
        self.major = major
        self.picture_path = picture_path

member_list = [
    UserInfo(0, '太郎', 21, '男', '法学部', 'image/taro.jpg'),
    UserInfo(1, '花子', 21, '女', '理学部', 'image/hanako.jpg'),
    UserInfo(2, '次郎', 20, '男', '文学部', 'image/jiro.jpg'),
    UserInfo(3, '涼子', 22, '女', '工学部', 'image/ryoko.jpg'),
]

@app.route('/')
def main():
    return render_template('main.html')

@app.route('/memberlist')
def load_member_list():
    return render_template('member_list.html', member_list=member_list)

@app.route('/terms')
def terms_of_service():
    return render_template('terms.html')

@app.errorhandler(404)
def redirect_main_page(error):
    return redirect(url_for('main'))

@app.route('/member/<int:member_number>')
def member_detail(member_number):
    for member in member_list:
        if member.member == member_number:
            return render_template('member_detail.html', member=member)
    return redirect(url_for('main'))

if __name__ == '__main__':
    app.run(debug=True)
