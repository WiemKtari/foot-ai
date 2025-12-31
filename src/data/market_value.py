import pandas as pd

def process_market_value(df: pd.DataFrame):
    df = df.rename(columns={"date_unix": "market_value_time"})

    latest = (
        df.sort_values("market_value_time")
        .groupby("player_id")
        .tail(1)
        [["player_id", "value", "market_value_time"]]
        .rename(columns={
            "value": "latest_market_value",
            "market_value_time": "latest_market_value_date"
        })
    )

    highest = df.loc[
        df.groupby("player_id")["value"].idxmax(),
        ["player_id", "value", "market_value_time"]
    ].rename(columns={
        "value": "highest_market_value",
        "market_value_time": "highest_market_value_date"
    })

    return latest, highest
