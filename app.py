
from flask import Flask, render_template, request
import joblib
from src.text_preprocessing import preprocess_text

# Create the Flask application
app = Flask(__name__)

# Load the trained sentiment analysis model
model = joblib.load("models/sentiment_model.pkl")


@app.route("/", methods=["GET", "POST"])
def home():
    # Initialize result variables
    review = ""
    sentiment = None
    confidence = None
    error = None

    # Handle the submitted review
    if request.method == "POST":
        # Get the review and remove surrounding spaces
        review = request.form.get("review", "").strip()

        # Validate the review
        if not review:
            error = "Please enter a review containing text."
        else:
            # Preprocess the review
            processed_review = preprocess_text(review)

            # Check whether meaningful words remain
            if not processed_review.strip():
                error = "Please enter a review containing meaningful words."
            else:
                # Predict the sentiment
                sentiment = model.predict([processed_review])[0]

                # Get estimated probabilities for each class
                probabilities = model.predict_proba([processed_review])[0]

                # Get the probability of the predicted class
                predicted_index = list(model.classes_).index(sentiment)
                confidence = round(
                    probabilities[predicted_index] * 100, 2
                )

    # Render the webpage with the results
    return render_template(
        "index.html",
        review=review,
        sentiment=sentiment,
        confidence=confidence,
        error=error
    )


# Start the Flask development server
if __name__ == "__main__":
    app.run(debug=True)
