def register_blueprints(app):
    from .book_controller import books_bp
    app.register_blueprint(books_bp)
