from aplicatie import app

@app.route('/admin/dashboard')
def home_admin():
    return "This is the admin dashboard"

