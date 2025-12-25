from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html', title='Home')

@app.route('/about')
def about():
    return render_template('about.html', title='About')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    message = None
    if request.method == 'POST':
        name = request.form.get('name')
        message = f'Thank you, {name}! Your message has been received.'
    return render_template('contact.html', title='Contact', message=message)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
