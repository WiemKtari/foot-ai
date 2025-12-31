import pandas as pd

def clean_profiles(df: pd.DataFrame) -> pd.DataFrame:
    # Remove rows with missing player names
    df = df[df["player_name"].notna()]

    # Normalize player names
    df["player_name"] = (
        df["player_name"]
        .astype(str)
        .str.replace("-", " ", regex=False)
        .str.title()
    )

    # Remove deceased players
    df = df[df["date_of_death"].isna()]
    df = df.drop(columns=["date_of_death"], errors="ignore")

    # Drop unused columns (player_name is intentionally kept)
    df = df.drop(columns=[
        "player_slug",
        "fourth_club_name", "fourth_club_url",
        "third_club_name", "third_club_url",
        "second_club_name", "second_club_url",
        "outfitter", "social_media_url",
        "contract_option",
        "date_of_last_contract_extension",
        "on_loan_from_club_id",
        "on_loan_from_club_name",
        "contract_there_expires",
        "name_in_home_country"
    ], errors="ignore")

    return df
