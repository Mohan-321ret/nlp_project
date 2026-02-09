import pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX

def run_sarimax_forecast():
    df = pd.read_csv("data/sales_data.csv")
    df['date'] = pd.to_datetime(df['date'])
    df.set_index('date', inplace=True)

    exog = df[['promotion']]

    model = SARIMAX(
        df['sales'],
        exog=exog,
        order=(1,1,1),
        seasonal_order=(1,1,1,7)
    )

    model_fit = model.fit(disp=False)

    # Assume no promotion in future
    future_exog = [[0], [0], [0]]
    forecast = model_fit.forecast(steps=3, exog=future_exog)

    print("SARIMAX Forecast (with external factor):")
    print(forecast)

    return forecast
