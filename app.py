from flask import Flask, render_template
from routes.auth import auth_bp
from routes.profile import profile_bp
from routes.tasks import tasks_bp
#from routes.session import session_bp   # ⬅ ADD THIS

app = Flask(__name__)
app.secret_key = "SUPER_SECRET_KEY"

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(profile_bp)
app.register_blueprint(tasks_bp)
#app.register_blueprint(session_bp)      # ⬅ ADD THIS

# -------------------------
# FRONTEND PAGE ROUTES HERE
# -------------------------

@app.route('/')
def home():
    return render_template('landing.html')

@app.route('/login')
def login_page():
    return render_template('login.html')

@app.route('/signup')
def signup_page():
    return render_template('signup.html')

@app.route('/dashboard')
def dashboard_page():
    return render_template('dashboard.html')

@app.route('/profile-setup')
def profile_setup_page():
    return render_template('profile-setup.html')

@app.route('/alumni-directory')
def alumni_directory_page():
    return render_template('alumni-directory.html')

@app.route('/student-directory')
def student_directory_page():
    return render_template('student-directory.html')

# Optional – landing button linking to directory hub (if required)
@app.route('/directory-hub')
def directory_hub_page():
    return render_template('directory-hub.html')

# -------------------------
# 🔥 END OF FRONTEND PAGES
# -------------------------

if __name__ == '__main__':
    app.run(debug=True)
