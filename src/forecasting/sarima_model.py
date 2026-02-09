import pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX

def run_sarima_forecast():
    df = pd.read_csv("data/sales_data.csv")
    df['date'] = pd.to_datetime(df['date'])
    df.set_index('date', inplace=True)

    model = SARIMAX(
        df['sales'],
        order=(1,1,1),
        seasonal_order=(1,1,1,7)
    )

    model_fit = model.fit(disp=False)
    forecast = model_fit.forecast(steps=3)

    print("SARIMA Forecast:")
    print(forecast)

    return forecast
