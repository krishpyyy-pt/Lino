from flask import Flask, request, render_template_string

# Create an instance of the Flask class
app = Flask(__name__)

# --- HTML Templates for our pages ---
# This is a simple way to write HTML inside Python for small projects
HOME_HTML = "<h1>Welcome to the Test Server!</h1><p>This is the server we will protect.</p>"
LOGIN_HTML = """
    <h1>Login Page</h1>
    <form method="post">
        Username: <input type="text" name="username"><br>
        Password: <input type="password" name="password"><br>
        <input type="submit" value="Login">
    </form>
"""
SEARCH_HTML = "<h1>Search</h1><p>You searched for: <strong>{{query}}</strong></p>"
FILE_HTML = "<h1>File Content</h1><p>Showing content for: <strong>{{filename}}</strong></p>"

# --- Page Routes ---

@app.route("/")
def home():
    """The homepage."""
    return HOME_HTML

@app.route("/login", methods=['GET', 'POST'])
def login():
    """A login page that accepts GET and POST requests."""
    if request.method == 'POST':
        # In a real app, you'd check the username/password. Here we just show them.
        username = request.form.get('username')
        password = request.form.get('password')
        return f"<h1>Logged in!</h1><p>Username received: {username}</p><p>Password received: {password}</p>"
    return LOGIN_HTML

@app.route("/search")
def search():
    """A search page that displays a query from the URL."""
    query = request.args.get('query', 'nothing') # Gets "?query=..." from URL
    # This render_template_string is how Flask safely handles variables in HTML
    return render_template_string(SEARCH_HTML, query=query)

@app.route("/get_file")
def get_file():
    """A page that pretends to show a file's contents."""
    filename = request.args.get('name', 'no file specified')
    return render_template_string(FILE_HTML, filename=filename)

# This allows us to run the server by running `python test_server.py`
if __name__ == "__main__":
    # Running on 0.0.0.0 makes it accessible from your local network
    # Debug=True gives helpful error messages while we're developing
    app.run(host='0.0.0.0', port=5000, debug=True)
