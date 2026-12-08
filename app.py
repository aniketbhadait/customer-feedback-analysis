import gradio as gr
import pandas as pd
import matplotlib.pyplot as plt
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import tempfile

# Initialize the sentiment analyzer
analyzer = SentimentIntensityAnalyzer()


def analyze_feedback(name, feedback, history):
    """Analyze customer feedback, update history, and generate a report."""

    history = history or []

    if not name or not name.strip() or not feedback or not feedback.strip():
        return (
            history,
            "⚠️ Please enter customer name and feedback.",
            pd.DataFrame(history, columns=["Customer", "Feedback", "Sentiment", "Score"]),
            None,
            None,
            len(history),
        )

    # Analyze sentiment
    result = analyzer.polarity_scores(feedback)
    score = result["compound"]

    # Classify sentiment
    if score >= 0.05:
        sentiment = "Customer is Happy 😊"
    elif score <= -0.05:
        sentiment = "Customer is Unhappy 😡"
    else:
        sentiment = "Customer is Neutral 😐"

    # Add the new feedback to history
    history = history + [{
        "Customer": name.strip(),
        "Feedback": feedback.strip(),
        "Sentiment": sentiment,
        "Score": score,
    }]

    df = pd.DataFrame(history)

    # Generate sentiment chart
    counts = df["Sentiment"].value_counts()
    fig, ax = plt.subplots()
    counts.plot(kind="bar", ax=ax, color=["coral", "black", "peru"])
    ax.set_title("Customer Feedback Analysis")
    ax.set_xlabel("Sentiment")
    ax.set_ylabel("Number of Customers")
    plt.tight_layout()

    # Generate downloadable CSV report
    temp = tempfile.NamedTemporaryFile(
        mode="w",
        suffix=".csv",
        delete=False,
        encoding="utf-8",
    )
    temp.close()
    df.to_csv(temp.name, index=False)

    return (
        history,
        f"✅ Feedback analyzed successfully! Result: {sentiment}",
        df,
        fig,
        temp.name,
        len(history),
    )


with gr.Blocks(title="Customer Feedback Analysis") as demo:
    gr.Markdown("# ⭐ Customer Feedback Analysis")
    gr.Markdown("Enter customer details and analyze customer satisfaction.")

    name = gr.Textbox(
        label="Enter Customer Name",
        placeholder="Enter customer name",
    )
    feedback = gr.Textbox(
        label="Enter Customer Feedback",
        placeholder="Write your feedback here...",
        lines=4,
    )

    history = gr.State([])

    button = gr.Button("Analyze Feedback", variant="primary")
    status = gr.Markdown()

    gr.Markdown("## 📋 Customer Feedback History")
    dataframe = gr.Dataframe(
        headers=["Customer", "Feedback", "Sentiment", "Score"],
        label="Feedback Records",
    )

    gr.Markdown("## 📊 Customer Satisfaction Chart")
    chart = gr.Plot()

    download = gr.DownloadButton(label="📥 Download All Reports")
    total = gr.Number(label="Total Customers", value=0, interactive=False)

    button.click(
        fn=analyze_feedback,
        inputs=[name, feedback, history],
        outputs=[history, status, dataframe, chart, download, total],
    )


if __name__ == "__main__":
    demo.launch(share=True)
