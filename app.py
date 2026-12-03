from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "change-this-in-prod"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name").strip()
        email = request.form.get("email").strip()
        age = request.form.get("age").strip()
        if not name:
            flash("Name is required", "danger")
            # return "Name is required"
        if not email:
            return "Email is required"
        if not age:
            return "Age is required"
        if not age.isdigit():
            return "Age must be numberS"
        flash("Registration successful!", "success")
        # message=request.form["message"] #can give key error#
        # return f"Hello {name}, your email is {email} and age id {age} "
    return render_template("contact.html")  # name=name


@app.route("/success")
def success():
    return "Registration successful"


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


@app.errorhandler(500)
def internal_server_error(error):
    return render_template("500.html"), 500


@app.route("/test-500")
def test_500():
    result = 10 / 0
    return str(result)


if __name__ == "__main__":
    app.run(
        debug=True  # debug=false to check 500 error
    )  # once you start application, it will automatically run unless you dont manually end
