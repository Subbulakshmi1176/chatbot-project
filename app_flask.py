from flask import Flask, request, render_template_string
from chatbot import chatbot_response

app = Flask(__name__)

HTML = '''
<!doctype html><title>Chatbot</title>
<form method="post">
  <input name="msg" autofocus>
  <input type="submit" value="Send">
</form>
<p>{{ reply }}</p>
'''

@app.route('/', methods=['GET','POST'])
def home():
    reply = ""
    if request.method == 'POST':
        user = request.form['msg']
        reply = chatbot_response(user)
    return render_template_string(HTML, reply=reply)

if __name__ == "__main__":
    app.run(debug=True)
