from . import db

class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    author = db.Column(db.String(255), nullable=False)
    published_date = db.Column(db.Date, nullable=True)
    isbn = db.Column(db.String(20), nullable=True)
    copies = db.Column(db.Integer, default=1)

    def __repr__(self):
        return f'<Book {self.title} by {self.author}>'
