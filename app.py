from flask import Flask, render_template, request
from inheritance_calculator import calculate_inheritance
from fractions import Fraction

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    inheritance = None

    if request.method == "POST":
        family = {
            "echtgenoot": request.form.get("echtgenoot") == "on",
            "echtgenote": request.form.get("echtgenote") == "on",
            "parents": {
                "father_alive": request.form.get("father") == "on",
                "mother_alive": request.form.get("mother") == "on",
                "paternal_grandfather_alive": False,
                "maternal_grandmother_alive": False,
                "paternal_grandmother_alive": False
            },
            "children": {
                "sons": int(request.form["sons"]),
                "daughters": int(request.form["daughters"]),
                "total_grandsons_via_sons": 0,
                "total_granddaughters_via_sons": 0
            },
            "siblings": {
                "brothers": int(request.form["brothers"]),
                "sisters": int(request.form["sisters"])
            }
        }

        inheritance = calculate_inheritance(family)

    return render_template("index.html", inheritance=inheritance, Fraction=Fraction)

if __name__ == "__main__":
    app.run(debug=True)