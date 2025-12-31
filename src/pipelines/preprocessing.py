from pathlib import Path

from src.data.load import (
    load_profiles,
    load_performances,
    load_national_performances,
    load_market_value
)
from src.data.profiles import clean_profiles
from src.data.performances import aggregate_performances, performance_trends
from src.data.national import aggregate_national
from src.data.market_value import process_market_value
from src.data.merge import (
    merge_profiles_and_performance,
    merge_national,
    merge_market_values
)

OUTPUT_PATH = Path("data/processed/final_scouting_df.csv")

def run():
    profiles = clean_profiles(load_profiles())

    performances = load_performances()
    career = aggregate_performances(performances)
    trends = performance_trends(performances)

    df = merge_profiles_and_performance(
        profiles, career, trends
    )

    national = aggregate_national(
        load_national_performances()
    )
    df = merge_national(df, national)

    latest_mv, highest_mv = process_market_value(
        load_market_value()
    )
    df = merge_market_values(df, latest_mv, highest_mv)

    df = df.dropna()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

    print(f"Saved: {OUTPUT_PATH}")

if __name__ == "__main__":
    run()
