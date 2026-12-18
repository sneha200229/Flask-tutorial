from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
    jsonify,
)
import os
from werkzeug.utils import secure_filename
from dotenv import load_dotenv
from users.routes import users_bp
from products.routes import products_bp
from flask_sqlalchemy import SQLAlchemy

load_dotenv()

app = Flask(__name__)

app.register_blueprint(users_bp)
app.register_blueprint(products_bp)
app.config["SQLALCHEMY_DATABASE_URI"] = (
    "sqlite:///app.db"  # represents which db using and path is in which file it will be stored
)
db = SQLAlchemy(app)  # connect sqlalchemy to flask


class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer)


@app.route("/")
def home():
    return "FLASK_SQLLITE+SQLALCHEMY is working"


@app.route("/create-user", methods=["POST"])
def create_user():
    # user = User(name="Rahul", email="rahul@gmail.com", age=25)
    data = request.get_json()
    name = data.get("name")
    email = data.get("email")
    age = data.get("age")
    user = User(name=name, email=email, age=age)
    db.session.add(user)
    db.session.commit()
    return jsonify({"message": "User created successfully!", "user_id": user.id})


@app.route("/getUsers", methods=["GET"])
def get_users():
    users = User.query.all()
    users_data = []
    for user in users:
        users_data.append(
            {"id": user.id, "name": user.name, "email": user.email, "age": user.age}
        )
    return jsonify(users_data)


@app.route("/getUser/<int:id>", methods=["GET"])
def getUser(id):
    user = db.get_or_404(User, id)
    return jsonify(
        {"id": user.id, "name": user.name, "email": user.email, "age": user.age}
    )


@app.route("/users1")
def users():
    users = User.query.all()
    return render_template("users.html", users=users)


@app.route("/users/<int:id>", methods=["PATCH"])
def updated_user(id):
    data = request.get_json()
    user = db.get_or_404(User, id)
    if "name" in data:
        user.name = data["name"]
    if "email" in data:
        user.email = data["email"]
    if "age" in data:
        user.age = data["age"]
    db.session.commit()
    return jsonify(
        {
            "message": "User data updated succesfully",
            "user": {
                "id": user.id,
                "name": user.name,
                "email": user.email,
                "age": user.age,
            },
        }
    )


# app.secret_key = os.getenv("SECRET_KEY")  # default_value
# app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")  # standard practicr
# UPLOAD_FOLDER = "uploads"
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# @app.route("/login")
# def login():
#     session["username"] = "Mohit"
#     return "Login successful"


# @app.route("/dashboard")
# def dashboard():
#     uname = session.get("username")
#     if not uname:
#         return "Login first"
#     return f"Welcome, {uname}"


# @app.route("/logout")
# def logout():
#     session.pop(
#         "uname", None
#     )  # if user dosent exist in session at all, to not give error, none is written
#     return "Logged out"


# @app.route("/")
# def home():
#     app_name = os.getenv("APP_NAME")
#     # return f"Welcome to {app_name}"
#     return render_template("index.html")


# @app.route("/about")
# def about():
#     return render_template("about.html")


# @app.route("/contact", methods=["GET", "POST"])
# def contact():
#     if request.method == "POST":
#         name = request.form.get("name").strip()
#         email = request.form.get("email").strip()
#         age = request.form.get("age").strip()
#         if not name:
#             flash("Name is required", "danger")
#             # return "Name is required"
#         if not email:
#             return "Email is required"
#         if not age:
#             return "Age is required"
#         if not age.isdigit():
#             return "Age must be numberS"
#         flash("Registration successful!", "success")
#         # message=request.form["message"] #can give key error#
#         # return f"Hello {name}, your email is {email} and age id {age} "
#     return render_template("contact.html")  # name=name


# @app.route("/success")
# def success():
#     return "Registration successful"


# @app.errorhandler(404)
# def page_not_found(error):
#     return render_template("404.html"), 404


# @app.errorhandler(500)
# def internal_server_error(error):
#     return render_template("500.html"), 500


# @app.route("/test-500")
# def test_500():
#     result = 10 / 0
#     return str(result)


# @app.route("/upload", methods=["GET", "POST"])
# def upload():
#     if request.method == "POST":
#         file = request.files.get("file")
#         if not file:
#             return "Please select a file!"
#         if file.filename == "":
#             return "Please select file!"
#         file.save(os.path.join(UPLOAD_FOLDER, secure_filename(file.filename)))
#         return "File uploaded successfully"
#     return render_template("upload.html")


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        # user = User(name="Mohit", email="mohit@gmail.com", age=30)
        # db.session.add(user)
        # db.session.commit()
        # print("user created succesfully")
    app.run(
        debug=True  # debug=false to check 500 error
    )  # once you start application, it will automatically run unless you dont manually end
