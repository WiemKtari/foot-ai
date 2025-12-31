# Columns your LLM pipeline expects
REQUIRED_COLUMNS = {
    "player_name",
    "age",
    "position",
    "nationality",
    "club",
    "appearances",
    "minutes_played",
    "goals",
    "assists",
    "shots_on_target_pct",
    "pass_accuracy",
    "national_team_caps",
    "national_team_goals",
    "market_value_eur",
    "market_value_rank",
    "height_cm",
    "preferred_foot",
    "duels_won_pct",
    "aerial_duels_won_pct",
    "yellow_cards",
    "red_cards"
}

def validate_schema(df):
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Schema validation failed. Missing columns: {missing}")
