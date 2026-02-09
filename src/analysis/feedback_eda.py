import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

def run_feedback_eda():
    df = pd.read_csv("data/customer_feedback.csv")

    os.makedirs("reports/plots", exist_ok=True)

    # Sentiment distribution
    sns.countplot(x='sentiment', data=df)
    plt.title("Customer Sentiment Distribution")
    plt.tight_layout()
    plt.savefig("reports/plots/sentiment_distribution.png")
    plt.close()

    print("Feedback EDA completed. Plot saved.")

if __name__ == "__main__":
    run_feedback_eda()
