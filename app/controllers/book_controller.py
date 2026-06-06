from flask import Blueprint, render_template, request, redirect, url_for
from ..models import Book
from .. import db
from datetime import datetime

books_bp = Blueprint('books', __name__)

@books_bp.route('/')
def index():
    books = Book.query.all()
    return render_template('index.html', books=books)

@books_bp.route('/books/create', methods=['POST'])
def create_book():
    title = request.form.get('title')
    author = request.form.get('author')
    published = request.form.get('published_date')
    isbn = request.form.get('isbn')
    copies = request.form.get('copies') or 1
    published_date = None
    try:
        if published:
            published_date = datetime.strptime(published, '%Y-%m-%d').date()
    except ValueError:
        published_date = None
    book = Book(title=title, author=author, published_date=published_date, isbn=isbn, copies=int(copies))
    db.session.add(book)
    db.session.commit()
    return redirect(url_for('books.index'))

@books_bp.route('/books/delete/<int:book_id>', methods=['POST'])
def delete_book(book_id):
    book = Book.query.get_or_404(book_id)
    db.session.delete(book)
    db.session.commit()
    return redirect(url_for('books.index'))
