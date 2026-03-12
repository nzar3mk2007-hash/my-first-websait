from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os
from datetime import datetime

app = Flask(__name__)

app.config['SECRET_KEY'] = "mcnvRGssF3848293bcjjiwehAb"
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///dbinfo.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)
    date_joined = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<User {self.username}>'

def init_db():
    with app.app_context():
        if not os.path.exists("dbinfo.db"):
            db.create_all()

init_db()

@app.route("/")
def index():
    users = User.query.all()
    print(f"عدد المستخدمين في القاعدة حالياً: {len(users)}") 
    return render_template("index.html", users=users)
    
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        un = request.form.get("username")
        ps = request.form.get("password")
        try:

            new_user = User(username=un, password=ps)
            db.session.add(new_user)
            db.session.commit()
            return redirect(url_for('index')) 
        except Exception as e:
            return f"حدث خطأ: {e}"
    
    return render_template("register.html")

if __name__ == "__main__":
    app.run(debug=True)
