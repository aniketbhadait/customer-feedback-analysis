# ⭐ Customer Feedback Analysis

### Analyze Customer Sentiment • Visualize Satisfaction • Generate Reports

A Python-based web application that analyzes customer feedback using **VADER Sentiment Analysis** and **Gradio**. The application evaluates customer reviews, identifies sentiment as Positive, Negative, or Neutral, visualizes customer satisfaction through interactive charts, and generates downloadable CSV reports.

---

## 📌 Project Overview

Understanding customer feedback is essential for improving products and services. This project provides a simple web-based solution to analyze customer opinions and understand their satisfaction levels.

Users can enter customer names and feedback, analyze sentiment automatically, view feedback history, visualize sentiment distribution, and download reports.

## 🏗️ Project Architecture

![Customer Feedback Analysis Architecture](architecture/customer-feedback-analysis-architecture.png)

### Workflow

1. **User Input:** Enter customer name and feedback.
2. **Sentiment Analysis:** VADER analyzes the feedback and calculates a compound sentiment score.
3. **Data Processing:** Python and Pandas process and store feedback records.
4. **Visualization:** Matplotlib generates a customer satisfaction chart.
5. **Output:** Display feedback history, sentiment results, and total customer count.
6. **Report Generation:** Export all feedback records into a downloadable CSV file.
7. **Web Interface:** Gradio provides an interactive interface.

---

## ✨ Features

- 👤 Enter customer name and feedback.
- 🧠 Automatic sentiment analysis using VADER.
- 😊 Identify positive customer feedback.
- 😐 Identify neutral customer feedback.
- 😡 Identify negative customer feedback.
- 📋 Maintain customer feedback history during the session.
- 📊 Visualize customer satisfaction using bar charts.
- 📥 Download customer feedback reports in CSV format.
- 🔢 Display total analyzed customer count.
- 🌐 Interactive web interface using Gradio.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Gradio | Web interface |
| VADER Sentiment | Sentiment analysis |
| Pandas | Data processing |
| Matplotlib | Data visualization |
| CSV | Report generation |

---

## 📂 Project Structure

```text
customer-feedback-analysis/
│
├── app.py
│
├── requirements.txt
│
├── README.md
│
├── .gitignore
│
└── architecture/
    └── customer-feedback-analysis-architecture.png
```

---

## ⚙️ Installation and Setup

Follow these steps to run the project on your local machine.

### 1. Clone the Repository

```bash
git clone https://github.com/vikasjagtap9696/customer-feedback-analysis.git
```

### 2. Navigate to the Project Directory

```bash
cd customer-feedback-analysis
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install Required Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Access the Application

After running the application, Gradio will provide a local URL.

Open the URL in your web browser to access the Customer Feedback Analysis application.

The application also uses `share=True` to generate a temporary public Gradio sharing link.

---

## 🧠 How Sentiment Analysis Works

This project uses **VADER (Valence Aware Dictionary and sEntiment Reasoner)** to analyze customer feedback.

VADER generates a compound sentiment score ranging from **-1 to +1**.

### Sentiment Classification

| Compound Score | Sentiment | Result |
|---|---|---|
| 0.05 to +1.00 | Positive | 😊 Happy |
| -0.05 to +0.05 | Neutral | 😐 Neutral |
| -1.00 to -0.05 | Negative | 😡 Unhappy |

### Example

| Customer | Feedback | Sentiment |
|---|---|---|
| Rahul | Excellent service! | 😊 Happy |
| Amit | The service was okay. | 😐 Neutral |
| Priya | Very bad experience. | 😡 Unhappy |

*Note: The exact sentiment score depends on the text analyzed by VADER.*

---

## 📊 Application Output

The application provides:

- Customer feedback records in a DataFrame.
- Sentiment classification for each customer.
- Customer satisfaction bar chart.
- Downloadable CSV report.
- Total number of analyzed customers.

---

## 📄 Requirements

The project requires the following Python libraries:

```text
gradio
pandas
matplotlib
vaderSentiment
```

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

## 🚀 Future Enhancements

- Integrate MySQL or PostgreSQL for permanent feedback storage.
- Add customer feedback analytics dashboard.
- Generate PDF reports.
- Add authentication and user management.
- Deploy the application on AWS.
- Add advanced sentiment analytics and filtering.

---

## ⚠️ Limitations

- Feedback history is maintained using Gradio session state.
- Customer records are not permanently stored in a database.
- CSV reports can be downloaded for external storage.
- VADER is primarily designed for English-language sentiment analysis and may not interpret every context, sarcasm, or complex expression correctly.

---

## 👨‍💻 Author

**Aniket Bhadait**

B.Sc. Computer Science | AWS & DevOps Enthusiast

- GitHub: https://github.com/aniketbhadait/

---

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub.

**Thank you for visiting my project!** 🚀
