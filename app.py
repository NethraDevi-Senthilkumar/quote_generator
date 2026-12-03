from flask import Flask, render_template, request
from quotes import init_db, fetch_and_save_quote, get_quote_history

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    data = None
    if request.method == 'POST':
        data = fetch_and_save_quote()
    
    history = get_quote_history()
    return render_template('index.html', data=data, history=history)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)