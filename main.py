from flask import Flask, render_template, request
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html") 
@app.route("/check", methods=["POST"])
def check_leap_year():
    try:
        year = int(request.form.get("year"))

        if year < 1:
            return render_template("index.html", error="Please enter a valid positive year.")

        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            result = f"{year} is a Leap Year!"
        else:
            result = f"{year} is Not a Leap Year!"

        return render_template("index.html", result=result)

    except ValueError:
        return render_template("index.html", error="Please enter a valid number.")

@app.route("/user")
def personal_page():
    username = request.args.get("username", "Guest")
    return render_template("personal_user.html", user=username)

@app.route("/page")
def page():
    return render_template("page.html", code=404) 

if __name__ == "__main__":
    app.run(debug=True)