import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")

def load_profiles() -> pd.DataFrame:
    return pd.read_csv(
        DATA_DIR / "player_profiles/player_profiles.csv"
    )

def load_performances() -> pd.DataFrame:
    return pd.read_csv(
        DATA_DIR / "player_performances/player_performances.csv"
    )

def load_national_performances() -> pd.DataFrame:
    return pd.read_csv(
        DATA_DIR / "player_national_performances/player_national_performances.csv"
    )

def load_market_value() -> pd.DataFrame:
    return pd.read_csv(
        DATA_DIR / "player_market_value/player_market_value.csv"
    )
