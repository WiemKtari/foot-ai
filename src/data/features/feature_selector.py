import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/processed/final_scouting_df.csv")

# Columns we want to keep for LLM report generation
SELECTED_FEATURES = [
    # Player Identity
    "player_name", "date_of_birth", "place_of_birth", "country_of_birth", "height", "citizenship", "foot",
    # Club Performance
    "current_club_name", "joined", "contract_expires", "total_matches", "total_minutes",
    "goals", "assists", "own_goals", "yellow_cards", "second_yellow_cards", "direct_red_cards",
    "clean_sheets", "num_competitions", "num_seasons", "goals_per_match", "assists_per_match",
    "goal_contributions", "goal_contribution_per_match", "cards_total", "cards_per_match",
    "clean_sheet_ratio", "penalty_goal_ratio", "avg_contribution_per_match", "contribution_std",
    "consistency_index",
    # National Team
    "total_national_matches", "total_national_goals", "goals_per_national_match",
    "num_teams_played_nationally", "national_competition_stability_index",
    # Market Value
    "latest_market_value", "latest_market_value_date", "highest_market_value", "highest_market_value_date"
]

def select_features(df: pd.DataFrame) -> pd.DataFrame:
    # Only keep columns that exist in the dataframe
    existing_columns = [col for col in SELECTED_FEATURES if col in df.columns]
    return df[existing_columns]

def run():
    df = pd.read_csv(DATA_PATH)
    df_selected = select_features(df)
    print("Selected Features:")
    print(df_selected.columns.tolist())
    
    # Optional: save selected features
    df_selected.to_csv("data/processed/final_scouting_df_selected.csv", index=False)
    print("Saved selected features to final_scouting_df_selected.csv")

if __name__ == "__main__":
    run()
