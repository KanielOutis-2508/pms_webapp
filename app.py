from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = {}

    if request.method == "POST":
        opening = float(request.form["opening"])
        closing = float(request.form["closing"])
        price = float(request.form["price"])
        pos = float(request.form["pos"])

        litres_sold = closing - opening
        total_sales = litres_sold * price

        def process_less(value, mode):
            if value == "":
                return 0
            value = float(value)
            return value * price if mode == "litres" else value

        less1 = process_less(request.form["less1"], request.form["type1"])
        less2 = process_less(request.form["less2"], request.form["type2"])
        less3 = process_less(request.form["less3"], request.form["type3"])

        total_lesses = pos + less1 + less2 + less3
        expected_cash = total_sales - total_lesses

        result = {
            "litres": round(litres_sold, 2),
            "sales": round(total_sales, 2),
            "lesses": round(total_lesses, 2),
            "cash": round(expected_cash, 2)
        }

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)