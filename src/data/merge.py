import pandas as pd

def merge_profiles_and_performance(
    profiles: pd.DataFrame,
    performance: pd.DataFrame,
    trends: pd.DataFrame
) -> pd.DataFrame:
    perf = performance.merge(
        trends,
        on="player_id",
        how="left"
    )

    return profiles.merge(
        perf,
        on="player_id",
        how="inner"
    )


def merge_national(df: pd.DataFrame, national: pd.DataFrame) -> pd.DataFrame:
    return df.merge(
        national,
        on="player_id",
        how="left"
    )


def merge_market_values(
    df: pd.DataFrame,
    latest_mv: pd.DataFrame,
    highest_mv: pd.DataFrame
) -> pd.DataFrame:
    df = df.merge(latest_mv, on="player_id", how="left")
    df = df.merge(highest_mv, on="player_id", how="left")
    return df
