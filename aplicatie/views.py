from aplicatie import app

from flask import redirect, render_template


@app.route('/')
def home():
    return render_template('home.html')



