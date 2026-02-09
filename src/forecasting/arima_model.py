import pandas as pd
from statsmodels.tsa.arima.model import ARIMA

def run_arima_forecast():
    df = pd.read_csv("data/sales_data.csv")
    df['date'] = pd.to_datetime(df['date'])
    df.set_index('date', inplace=True)

    model = ARIMA(df['sales'], order=(1,1,1))
    model_fit = model.fit()

    forecast = model_fit.forecast(steps=3)

    print("ARIMA Forecast:")
    print(forecast)

    return forecast
