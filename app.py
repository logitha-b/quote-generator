from flask import Flask, render_template, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import requests

app=Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///quote.db'

db=SQLAlchemy(app)

class Quote(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    content=db.Column(db.String(300),nullable=False)
    author=db.Column(db.String(100),nullable=False)

with app.app_context():
    db.create_all()

@app.route("/",methods=["GET","POST"])
@app.route("/home",methods=["GET","POST"])

def home():
    quotes=Quote.query.all()
    return render_template("index.html",quotes=quotes)

@app.route("/generate/",methods=["POST"])
def generate_quote():
    url="https://zenquotes.io/api/random"
   
    response=requests.get(url)
    data=response.json()
    quote_content=data[0]["q"]
    quote_author=data[0]["a"]
    new_quote=Quote(
        content=quote_content,
        author=quote_author
        )
    db.session.add(new_quote)
    db.session.commit()
    return redirect (url_for("home"))

@app.route("/delete/<int:quote_id>",methods=["POST"])
def delete_quote(quote_id):
    quote=Quote.query.get(quote_id)
    db.session.delete(quote)
    db.session.commit()
    return redirect (url_for("home"))

if(__name__ == "__main__"):
    app.run(debug=True)
