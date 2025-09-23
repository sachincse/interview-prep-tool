from backend import create_app, db
# from flask_migrate import upgrade # Not strictly needed here, `flask db upgrade` is a CLI command

app = create_app()

# We'll rely on `flask run` and FLASK_APP for running.
# The `if __name__ == '__main__':` block is often removed when using create_app factory
# with `flask run`, as Flask will call create_app directly.
# However, for convenience in some IDEs or direct script execution, you can keep a simple `app.run()`
# For now, let's keep it minimal for `flask run` via FLASK_APP.

# If you want to keep a direct run option for development:
if __name__ == '__main__':
    app.run(debug=True)