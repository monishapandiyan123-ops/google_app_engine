from flask import Flask, request, redirect, url_for, session, render_template_string
import random

app = Flask(__name__)
app.secret_key = 'supersecretkey'   # Step 1: session security

# Step 2: Templates
LOGIN_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Login</title>
    <style>
        body { font-family: Arial; background: #f2f2f2; text-align: center; }
        .box { margin-top: 100px; padding: 20px; background: white; display: inline-block; border-radius: 10px; }
        input { margin: 10px; padding: 10px; }
        button { padding: 10px 20px; background: #007BFF; color: white; border: none; }
    </style>
</head>
<body>
    <div class="box">
        <h2>Login</h2>
        <form method="POST">
            <input type="text" name="username" placeholder="Username" required><br>
            <input type="password" name="password" placeholder="Password" required><br>
            <button type="submit">Login</button>
        </form>
        <p style="color:red;">{{ error }}</p>
    </div>
</body>
</html>
"""

PORTAL_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Cloud Portal</title>
    <style>
        body { font-family: Arial; background: #e6f2ff; text-align: center; }
        .box { margin-top: 100px; padding: 20px; background: white; display: inline-block; border-radius: 10px; }
        a { display: block; margin-top: 20px; color: red; }
    </style>
</head>
<body>
    <div class="box">
        <h2>Welcome {{ user }}</h2>
        <h3>☁ Cloud Fact:</h3>
        <p>{{ fact }}</p>
        <a href="/logout">Logout</a>
    </div>
</body>
</html>
"""

# Step 5: Dynamic cloud facts
facts = [
    "Cloud computing allows scalable resources on demand.",
    "AWS, Azure, and GCP are major cloud providers.",
    "Serverless computing removes infrastructure management.",
    "Cloud storage provides high availability and redundancy.",
    "Virtualization is the backbone of cloud computing."
]

# Step 3: Login Route
@app.route('/', methods=['GET', 'POST'])
def login():
    error = ""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username == "admin" and password == "123":
            session['user'] = username
            return redirect(url_for('portal'))
        else:
            error = "Invalid credentials!"

    return render_template_string(LOGIN_HTML, error=error)

# Step 4: Protected Portal
@app.route('/portal')
def portal():
    if 'user' not in session:
        return redirect(url_for('login'))

    fact = random.choice(facts)
    return render_template_string(PORTAL_HTML, user=session['user'], fact=fact)

# Step 6: Logout
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True, port=5001)
