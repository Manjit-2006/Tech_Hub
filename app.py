from flask import Flask,render_template,url_for,redirect,flash
from forms import SignupForm, LoginForm

app = Flask(__name__)

app.config["SECRET_KEY"] = "b303b42d5fc0cbcf68602c5b6bfa21e5"

@app.route("/")
@app.route("/home")
def home():
    return render_template("home.html", title="Home")

@app.route("/login", methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        email = form.email.data
        pw = form.password.data
        flash("Logged in Successfully!", "success")
        return redirect(url_for("home"))
    return render_template("login.html", title="Login", form=form)


@app.route("/signup", methods = ['GET','POST'])
def signup():
    form = SignupForm()  # object of SignupForm class
    if form.validate_on_submit():
        flash(f"Succesfully Registered {form.username.data}")
        return redirect(url_for("home"))
    return render_template("signup.html", title="Signup", form=form)

if __name__ == "__main__":
    app.run(debug=True)