import pandas as pd

CAREER_STATE_MAP = {
    "CURRENT_NATIONAL_PLAYER": 3,
    "RECENT_NATIONAL_PLAYER": 2,
    "FORMER_NATIONAL_PLAYER": 1,
    "RETIRED_NATIONAL_PLAYER": 0
}

def aggregate_national(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop(columns=["debut_game_id", "debut", "coach_id"])

    agg = df.groupby("player_id").agg(
        total_national_matches=("matches", "sum"),
        total_national_goals=("goals", "sum"),
        num_teams_played_nationally=("team_id", "nunique"),
        primary_shirt_number_nationally=(
            "shirt_number",
            lambda x: x.mode()[0] if not x.mode().empty else None
        ),
        career_progression_nationally=(
            "career_state",
            lambda x: max(
                CAREER_STATE_MAP[i]
                for i in x if i in CAREER_STATE_MAP
            )
        )
    ).reset_index()

    agg["goals_per_national_match"] = (
        agg["total_national_goals"] /
        agg["total_national_matches"]
    ).fillna(0)

    agg["national_competition_stability_index"] = (
        1 / agg["num_teams_played_nationally"]
    ).fillna(0)

    return agg
