from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient

app = Flask(__name__)

# Replace with your actual MongoDB URI
client = MongoClient("mongodb+srv://rishika_9963:mirit123@cluster0.56vmuwb.mongodb.net/")
db = client.workshop_db
feedback_collection = db.feedback

@app.route("/")
def index():
    # Show form to submit feedback
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit_feedback():
    workshop = request.form.get("workshop")
    rating = int(request.form.get("rating"))
    comment = request.form.get("comment")

    # Save feedback in MongoDB
    feedback_collection.insert_one({
        "workshop": workshop,
        "rating": rating,
        "comment": comment
    })

    return redirect(url_for("index"))

@app.route("/results")
def results():
    # Aggregate average rating per workshop
    pipeline = [
        {"$group": {
            "_id": "$workshop",
            "average_rating": {"$avg": "$rating"},
            "count": {"$sum": 1}
        }}
    ]
    stats = list(feedback_collection.aggregate(pipeline))
    return render_template("results.html", stats=stats)

if __name__ == "__main__":
    app.run(debug=True)
