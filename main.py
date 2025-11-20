from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
# Example database URI for SQLAlchemy
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///db.db'
# Disable modification tracking to save resources
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize the database
db = SQLAlchemy(app)

# Define the Message model with id, user, content, and created_date fields
class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user = db.Column(db.String(200), nullable=False)
    content = db.Column(db.String(500), nullable=False)
    created_date = db.Column(db.DateTime(), default=datetime.utcnow)

@app.route('/<name>', methods=['GET', 'POST'])
def start_page(name):
    if request.method == 'POST':
        new_message = Message(
            user=name,
            content=request.form['content']
        )
        db.session.add(new_message)
        db.session.commit()
    messages = Message.query.order_by(Message.created_date).all()
    return render_template('index.html', messages=messages, name=name)

if __name__ == '__main__':
    app.run(debug=True)
