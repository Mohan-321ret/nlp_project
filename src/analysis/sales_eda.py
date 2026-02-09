import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def run_sales_eda():
    df = pd.read_csv("data/sales_data.csv")
    df['date'] = pd.to_datetime(df['date'])
    df.set_index('date', inplace=True)

    os.makedirs("reports/plots", exist_ok=True)

    # Sales trend
    plt.figure(figsize=(8,4))
    plt.plot(df.index, df['sales'], marker='o')
    plt.title("Sales Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig("reports/plots/sales_trend.png")
    plt.close()

    # Promotion impact
    sns.boxplot(x=df['promotion'], y=df['sales'])
    plt.title("Promotion Impact on Sales")
    plt.tight_layout()
    plt.savefig("reports/plots/promotion_impact.png")
    plt.close()

    print("Sales EDA completed. Plots saved.")

if __name__ == "__main__":
    run_sales_eda()
