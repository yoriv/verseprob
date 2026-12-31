import pandas as pd

def rising_temperature(weather: pd.DataFrame) -> pd.DataFrame:
    weather['recordDate'] = pd.to_datetime(weather['recordDate'])

    today = weather.copy()
    yesterday = weather.copy()

    merged = today.merge(
        yesterday,
        left_on='recordDate',
        right_on='recordDate',
        how='inner'
    )

    yesterday['recordDate'] += pd.Timedelta(days=1)

    merged = today.merge(
        yesterday,
        on='recordDate',
        suffixes=('_today', '_yesterday')
    )

    result = merged[
        merged['temperature_today'] > merged['temperature_yesterday']
    ]

    return result[['id_today']].rename(columns={'id_today': 'id'})