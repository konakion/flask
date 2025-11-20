from main import app, db, Message

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        print("Tables created in db.db")
