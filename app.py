from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DB = 'recipes.db'

# --- DB Setup ---
def init_db():
    with sqlite3.connect(DB) as conn:
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS recipes (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                ingredients TEXT NOT NULL,
                instructions TEXT
            )
        ''')
    print("Database initialized.")

# --- Routes ---
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add', methods=['GET', 'POST'])
def add_recipe():
    if request.method == 'POST':
        name = request.form['name']
        ingredients = request.form['ingredients']
        instructions = request.form['instructions']

        with sqlite3.connect(DB) as conn:
            c = conn.cursor()
            c.execute('INSERT INTO recipes (name, ingredients, instructions) VALUES (?, ?, ?)',
                      (name, ingredients, instructions))
            conn.commit()

        return redirect(url_for('list_recipes'))
    return render_template('add_recipe.html')

@app.route('/recipes')
def list_recipes():
    with sqlite3.connect(DB) as conn:
        c = conn.cursor()
        c.execute('SELECT * FROM recipes')
        recipes = c.fetchall()
    return render_template('list_recipes.html', recipes=recipes)

# --- Run ---
if __name__ == '__main__':
    init_db()
    app.run(debug=True)

