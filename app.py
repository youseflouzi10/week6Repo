from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate


app = Flask(__name__)


app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://username:password@localhost/dbname'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


app.config['SECRET_KEY'] = 'your_secret_key'

db = SQLAlchemy(app)


migrate = Migrate(app, db)




@app.route('/')
def home():
    return redirect(url_for('login'))



@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
    
        return redirect(url_for('analyze'))
    return render_template('login.html')



@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        
        return redirect(url_for('analyze'))
    return render_template('register.html')


@app.route('/analyze', methods=['GET', 'POST'])
def analyze():
    result = None

    if request.method == 'POST':
        text = request.form.get('text')

        # placeholder sentiment (replace with ML model later)
        result = "Positive"

    return render_template('analyze.html', result=result)


@app.route('/history')
def history():
    return render_template('history.html')



@app.route('/profile')
def profile():
    
    return render_template('profile.html')



if __name__ == '__main__':
    app.run(debug=True)