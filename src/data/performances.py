import pandas as pd

def aggregate_performances(df: pd.DataFrame) -> pd.DataFrame:
    df["nb_in_group"] = df["nb_in_group"].fillna(0)

    career_agg = df.groupby("player_id").agg({
        "nb_on_pitch": "sum",
        "minutes_played": "sum",
        "goals": "sum",
        "assists": "sum",
        "own_goals": "sum",
        "yellow_cards": "sum",
        "second_yellow_cards": "sum",
        "direct_red_cards": "sum",
        "penalty_goals": "sum",
        "clean_sheets": "sum",
        "competition_id": "nunique",
        "season_name": "nunique"
    }).reset_index()

    career_agg.rename(columns={
        "nb_on_pitch": "total_matches",
        "minutes_played": "total_minutes",
        "competition_id": "num_competitions",
        "season_name": "num_seasons"
    }, inplace=True)

    career_agg["goals_per_match"] = career_agg["goals"] / career_agg["total_matches"]
    career_agg["assists_per_match"] = career_agg["assists"] / career_agg["total_matches"]
    career_agg["goal_contributions"] = career_agg["goals"] + career_agg["assists"]
    career_agg["goal_contribution_per_match"] = (
        career_agg["goal_contributions"] / career_agg["total_matches"]
    )

    career_agg["cards_total"] = (
        career_agg["yellow_cards"] +
        career_agg["second_yellow_cards"] +
        career_agg["direct_red_cards"]
    )

    career_agg["cards_per_match"] = (
        career_agg["cards_total"] / career_agg["total_matches"]
    )

    career_agg["clean_sheet_ratio"] = (
        career_agg["clean_sheets"] / career_agg["total_matches"]
    )

    career_agg["penalty_goal_ratio"] = (
        career_agg["penalty_goals"] /
        career_agg["goals"].replace(0, pd.NA)
    )

    return career_agg


def performance_trends(df: pd.DataFrame) -> pd.DataFrame:
    season_agg = df.groupby(
        ["player_id", "season_name"]
    ).agg({
        "nb_on_pitch": "sum",
        "goals": "sum",
        "assists": "sum"
    }).reset_index()

    season_agg.rename(
        columns={"nb_on_pitch": "matches_season"},
        inplace=True
    )

    season_agg["contribution_per_match"] = (
        (season_agg["goals"] + season_agg["assists"]) /
        season_agg["matches_season"]
    )

    trend = season_agg.groupby("player_id").agg({
        "contribution_per_match": ["mean", "std"]
    }).reset_index()

    trend.columns = [
        "player_id",
        "avg_contribution_per_match",
        "contribution_std"
    ]

    trend["consistency_index"] = (
        1 / trend["contribution_std"].replace(0, pd.NA)
    )

    return trend
