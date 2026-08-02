from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

all_books = [
     {
        "title": "Harry Potter",
        "author": "J. K. Rowling",
        "rating": 9,
    }
]

@app.route('/')
def home():
    amount = len(all_books)
    return render_template("index.html", all_books=all_books, amount=amount)


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        new_book = {
            "title": request.form["title"],
            "author": request.form["author"],
            "rating": request.form["rating"],
        }
        all_books.append(new_book)
        return redirect(url_for('home'))
    return render_template("add.html", all_books=all_books)


if __name__ == "__main__":
    app.run(debug=True)

