from flask import Flask,render_template,request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configure SQLite database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False  # Avoids a warning

db = SQLAlchemy(app)

@app.route("/")
def main():
    return render_template('index.html')

@app.route('/dashboard', methods=['POST'])
def dashboard():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        print(username, password)
        return 'damn'

class Profile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=False, nullable=False)
    password = db.Column(db.String(40), unique=False, nullable=False)
    admin = db.Column(db.Boolean(), unique=False, nullable=False)

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run()