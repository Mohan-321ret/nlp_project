def generate_insights(arima_fc, sarima_fc, sarimax_fc, sentiment_df):
    insights = []

    avg_sales = sarimax_fc.mean()
    if avg_sales > 1800:
        insights.append(f"Sales are projected to remain strong with an average forecast of {avg_sales:.0f} units.")
    else:
        insights.append("Sales forecasts indicate possible slowdown.")

    pos = (sentiment_df['predicted_sentiment']=='positive').sum()
    neg = (sentiment_df['predicted_sentiment']=='negative').sum()

    if neg > pos:
        insights.append("Negative customer sentiment is significant, driven by delivery and support issues.")
        insights.append("Customer dissatisfaction may negatively impact future sales. Improving logistics is recommended.")
    else:
        insights.append("Customer sentiment is largely positive, supporting sales growth.")

    return insights


def save_insights(insights):
    with open("reports/final_insights.txt","w") as f:
        for i, ins in enumerate(insights,1):
            f.write(f"{i}. {ins}\n")
