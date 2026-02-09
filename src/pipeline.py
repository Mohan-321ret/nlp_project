from src.analysis.sales_eda import run_sales_eda
from src.analysis.feedback_eda import run_feedback_eda
from src.forecasting.arima_model import run_arima_forecast
from src.forecasting.sarima_model import run_sarima_forecast
from src.forecasting.sarimax_model import run_sarimax_forecast
from src.nlp.sentiment import run_sentiment_analysis
from src.genai.insight_generator import generate_insights, save_insights

def run_pipeline():
    print("Running Sales EDA...")
    run_sales_eda()

    print("Running Feedback EDA...")
    run_feedback_eda()

    print("Running ARIMA Forecast...")
    arima_fc = run_arima_forecast()

    print("Running SARIMA Forecast...")
    sarima_fc = run_sarima_forecast()

    print("Running SARIMAX Forecast...")
    sarimax_fc = run_sarimax_forecast()

    print("Running NLP Sentiment Analysis...")
    sentiment_df = run_sentiment_analysis()

    print("Generating GenAI Insights...")
    insights = generate_insights(arima_fc, sarima_fc, sarimax_fc, sentiment_df)

    print("\n=== BUSINESS INSIGHTS ===")
    for i, ins in enumerate(insights,1):
        print(f"{i}. {ins}")

    save_insights(insights)
    print("\nPipeline completed successfully.")
