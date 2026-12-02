
# Intelligent Product Review Analysis and Sentiment Classification Using NLP and Machine Learning

## Project Overview

This project focuses on analyzing customer product reviews using Natural Language Processing (NLP) and Machine Learning techniques.

The main objective is to classify customer reviews into three sentiment categories:

- Positive
- Negative
- Neutral

The project uses TF-IDF Vectorization for text feature extraction and Logistic Regression for sentiment classification.

A Flask web application allows users to enter a product review and get its predicted sentiment along with a confidence score.

Power BI is used to create interactive dashboards for analyzing customer feedback, product performance, sentiment distribution, and review trends.

---

## Project Objectives

- Analyze customer product reviews.
- Clean and preprocess raw text data.
- Perform sentiment classification using Machine Learning.
- Identify positive, negative, and neutral customer opinions.
- Analyze product ratings and customer feedback.
- Identify products with a higher percentage of negative reviews.
- Visualize insights using interactive Power BI dashboards.
- Build a web application for real-time review sentiment prediction.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| TF-IDF | Text feature extraction |
| Logistic Regression | Sentiment classification |
| NLTK / Scikit-learn stopwords | Text preprocessing |
| Flask | Web application |
| HTML | Web page structure |
| CSS | Web page styling |
| Joblib | Saving and loading the trained model |
| Power BI | Interactive data visualization |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Jupyter Notebook | Model development and analysis |

---

## Dataset Description

The project uses a product reviews dataset containing customer feedback and product information.

Important dataset columns include:

| Column | Description |
|---|---|
| id | Unique review identifier |
| name | Product name |
| brand | Product brand |
| categories | Product categories |
| reviews.rating | Customer rating |
| reviews.text | Full customer review |
| reviews.title | Review summary |
| reviews.username | Customer username |

The dataset contains approximately 568K reviews used for analysis.

---

## Project Workflow

### 1. Data Inspection and Exploration

- Loaded the raw dataset using Pandas.
- Inspected dataset structure and columns.
- Checked missing values and duplicate records.
- Explored ratings and review distribution.
- Analyzed the dataset before model development.

### 2. Text Preprocessing

Customer reviews were cleaned before applying Machine Learning.

The preprocessing steps include:

- Converting text into lowercase.
- Removing URLs.
- Removing HTML tags.
- Removing punctuation and special characters.
- Removing extra whitespace.
- Removing stopwords while preserving important negation words such as "not", "no", and "never".

### 3. Sentiment Classification

Reviews are classified into three categories:

- Positive
- Negative
- Neutral

### 4. Train-Test Split

The dataset was divided into training and testing sets using an 80:20 split.

Stratified sampling was used to maintain the class distribution in both sets.

### 5. Feature Extraction Using TF-IDF

TF-IDF (Term Frequency-Inverse Document Frequency) converts text reviews into numerical features.

It helps the Machine Learning model understand the importance of words in customer reviews.

The project uses:

- Maximum features: 50,000
- N-gram range: (1, 2)
- Minimum document frequency: 2
- Maximum document frequency: 0.95

### 6. Machine Learning Model

Logistic Regression is used for sentiment classification.

The model learns patterns from the numerical text features and predicts whether a review is Positive, Negative, or Neutral.

Class weighting is used to address the imbalance between sentiment categories.

### 7. Model Evaluation

The trained model is evaluated using classification metrics such as:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

These metrics help evaluate the model's classification performance.

### 8. Model Saving

The trained Machine Learning pipeline is saved using Joblib.

File:

`models/sentiment_model.pkl`

### 9. Flask Web Application

A Flask application provides an interface where users can:

- Enter a product review.
- Submit the review.
- Get the predicted sentiment.
- View the prediction confidence score.

The application uses the saved Machine Learning pipeline to generate predictions.

---

## Power BI Dashboards

The project includes three interactive Power BI dashboard pages.

### Page 1: Product Review Analysis

**Objective:** To provide an overall overview of customer reviews, product ratings, and sentiment distribution.

**Visualizations:**

1. Total Reviews – Displays the total number of customer reviews.
2. Positive Reviews (%) – Shows the percentage of positive reviews.
3. Negative Reviews (%) – Shows the percentage of negative reviews.
4. Average Rating – Displays the average customer rating.
5. Sentiment Distribution – Donut chart showing Positive, Negative, and Neutral reviews.
6. Rating Distribution – Displays the number of reviews for each rating score from 1 to 5.
7. Top 10 Most Reviewed Products – Compares review counts and sentiment composition across popular products.
8. Customer Reviews Trend Over Time – Shows how review volume changes over time.

**Key Insights:**

- Approximately 568.45K customer reviews are analyzed.
- 78.07% of reviews are Positive.
- 14.43% of reviews are Negative.
- 7.50% of reviews are Neutral.
- The average product rating is 4.18 out of 5.
- 5-star reviews contribute the largest share of ratings.

### Page 2: Customer Feedback Insights

**Objective:** To understand customer satisfaction and identify products receiving positive and negative feedback.

**Visualizations:**

1. Sentiment by Rating – Shows the relationship between numerical ratings and review sentiment.
2. Products with Most Positive Reviews – Identifies products receiving the highest number of positive reviews.
3. Products with Most Negative Reviews – Identifies products receiving the highest number of negative reviews.
4. Review Length Distribution – Categorizes reviews into Long, Medium, and Short based on text length.
5. Customer Review Details – Displays Product ID, Score, Sentiment, Summary, and Review Text.

**Key Insights:**

- Higher ratings generally contain more positive reviews.
- Lower ratings help identify products receiving negative feedback.
- Product-wise analysis helps identify customer satisfaction patterns.
- Review details allow deeper investigation of customer complaints and appreciation.
- Review length analysis provides an overview of how detailed customer feedback is.

### Page 3: Sentiment Analysis & Insights

**Objective:** To analyze product-level sentiment patterns, identify potential product risks, and understand sentiment changes over time.

**Visualizations:**

1. Average Rating – Gauge chart displaying the average customer rating.
2. Sentiment Slicer – Allows users to filter the dashboard by sentiment category.
3. Review Year Slicer – Allows year-wise analysis.
4. Product Sentiment Heatmap – Displays Positive, Negative, and Neutral sentiment percentages for individual products using conditional formatting.
5. Product Risk Map – Scatter chart comparing the number of reviews with the percentage of negative reviews.
6. Sentiment Mix by Year – 100% stacked column chart showing the yearly composition of Positive, Negative, and Neutral reviews.

**Key Insights:**

- The heatmap helps identify products with a higher negative sentiment percentage.
- The Product Risk Map helps identify products that may require further investigation.
- Products with high review volume and high negative sentiment can be prioritized for analysis.
- Year-wise sentiment analysis helps identify changes in customer opinions over time.

---

## Project Structure

```text
Product-Review-Sentiment-Analysis/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── raw/
│   │   └── Reviews.csv
│   │
│   └── processed/
│       ├── reviews_with_sentiment.csv
│       └── reviews_processed.csv
│
├── models/
│   └── sentiment_model.pkl
│
├── notebooks/
│   └── 01_data_inspection.ipynb
│
├── src/
│   └── text_preprocessing.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── visualization/
    ├── confusion_matrix.png
    ├── classwise_f1_score.png
    └── model_performance.png
```

*Note: Update this structure according to the actual files and folders in your GitHub repository. Add your Power BI `.pbix` file and dashboard screenshots if you want to share them.*

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd Product-Review-Sentiment-Analysis
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Flask Application

```bash
python app.py
```

Open the following URL in your browser:

```text
http://127.0.0.1:5000/
```

---

## Web Application

The Flask application provides a simple interface for entering customer reviews and predicting their sentiment.

**Application Workflow:**

1. User enters a product review.
2. The review is cleaned using the preprocessing function.
3. The saved Machine Learning pipeline processes the review.
4. Logistic Regression predicts the sentiment.
5. The application displays the predicted sentiment and confidence score.

---

## Flask Web Application

The project includes a web application developed using Flask, HTML, and CSS. It allows users to enter product reviews and get real-time sentiment predictions using the trained Machine Learning model.

### 1. Home Page

Users can enter their product reviews in the input box.

![Flask Home Page](screenshots/Home_page.png)

### 2. Positive Sentiment Prediction

Displays the predicted Positive sentiment along with its confidence score.

![Positive Sentiment](screenshots/positive_review.png)

### 3. Negative Sentiment Prediction

Displays the predicted Negative sentiment along with its confidence score.

![Negative Sentiment](screenshots/negative_review.png)


## Challenges

- Handling imbalanced sentiment classes.
- Cleaning unstructured customer review text.
- Converting text into numerical features.
- Improving classification performance across all sentiment categories.
- Analyzing a large volume of customer reviews.
- Presenting complex review data through meaningful dashboards.

---

## Power BI Dashboard Preview

The project includes three interactive Power BI dashboard pages designed to analyze customer reviews, product performance, and sentiment patterns.

### Dashboard 1: Product Review Analysis

This dashboard provides an overall overview of customer reviews, sentiment distribution, product ratings, and review trends over time.

![Product Review Analysis Dashboard](screenshots/Page 1-Overview.png)

### Dashboard 2: Customer Feedback Insights

This dashboard analyzes customer satisfaction, products with the most positive and negative reviews, review length distribution, and detailed customer feedback.

![Customer Feedback Insights Dashboard](screenshots/Page 2-Customer Feedback.png)

### Dashboard 3: Sentiment Analysis & Insights

This dashboard focuses on product-level sentiment analysis, potential product risks, sentiment distribution by year, and interactive filtering.

![Sentiment Analysis and Insights Dashboard](screenshots/Page 3-Sentiment Analysis.png)

## Future Improvements

- Experiment with advanced Machine Learning and Deep Learning models.
- Improve classification performance for minority sentiment classes.
- Add aspect-based sentiment analysis.
- Include product recommendation insights.
- Improve the web application with additional analytics features.
- Deploy the application online.

---

## Conclusion

This project combines Natural Language Processing, Machine Learning, Flask, and Power BI to analyze customer product reviews.

It classifies customer opinions into Positive, Negative, and Neutral categories and provides interactive dashboards for exploring customer satisfaction, product performance, and sentiment trends.

The project demonstrates how customer feedback can be transformed into meaningful insights that may help businesses understand customer experiences and identify areas for improvement.

---

## Author

**Khushi Mishra**

B.Tech Computer Science and Engineering

Skills: Python | SQL | Machine Learning | NLP | Power BI | Flask

GitHub: @khushimishra54