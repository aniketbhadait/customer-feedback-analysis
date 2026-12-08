# ⭐ Customer Feedback Analysis

A Python web application built with **Gradio** that analyzes customer feedback using **VADER Sentiment Analysis**. It classifies feedback as positive, negative, or neutral and displays the results in a table and chart.

## Features

- Enter customer name and written feedback
- Analyze sentiment using VADER
- Classify feedback as Happy, Unhappy, or Neutral
- View all feedback records in a table
- Visualize customer sentiment in a bar chart
- Download all feedback records as a CSV report
- Track the total number of analyzed customers

## Tech Stack

- Python
- Gradio
- Pandas
- Matplotlib
- VADER Sentiment

## Project Structure

```text
customer-feedback-analysis/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/customer-feedback-analysis.git
cd customer-feedback-analysis
```

### 2. Create and activate a virtual environment

**Windows:**
```bash
python -m venv venv
venv\\Scripts\\activate
```

**Linux / macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the application

```bash
python app.py
```

Gradio will display a local URL in the terminal. Open it in your browser.

> The application uses `demo.launch(share=True)`, which also requests a temporary public Gradio share link. Remove `share=True` if you only want local access.

## How Sentiment Classification Works

The VADER analyzer returns a compound sentiment score between -1 and +1.

| Compound score | Classification |
|---|---|
| 0.05 and above | Positive / Happy |
| -0.05 and below | Negative / Unhappy |
| Between -0.05 and 0.05 | Neutral |

## Upload to GitHub

Create a new empty GitHub repository, then run:

```bash
git init
git add .
git commit -m "Initial commit: Customer Feedback Analysis"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/customer-feedback-analysis.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

## Note

Feedback history is held in Gradio session state while the app session is active. This starter project does not use a database, so records are not permanently stored after the session ends.
