from flask import Flask, render_template, request, json
import telebot

app = Flask(__name__)

token = '5819364694:AAHuKuN38VISs_NvM74k0yCZp0m5Y1wxm78'
bot = telebot.TeleBot(token)

chat_id = '1297593069'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/', methods=['POST'])
def submit():
    name = request.form.get('name')
    phone = request.form.get('phone')
    email = request.form.get('email')
    msg = request.form.get('message')
    data = {'name' : name, 
            'phone' : phone,
            'email': email, 
            'msg': msg}
    formatted_data = json.dumps(data, indent=4, sort_keys=True, ensure_ascii=False)
    bot.send_message(chat_id, formatted_data)
    print(formatted_data)
    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')