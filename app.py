import os

# Use the application factory from my_paldea
from my_paldea import create_app

app = create_app()

if __name__ == '__main__':
    debug = os.getenv('DEBUG', 'False').lower() in ('true', '1', 'yes')
    app.run(debug=debug)
