import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/processed/final_scouting_df.csv")  # or preprocessed if you renamed it

def run():
    df = pd.read_csv(DATA_PATH)

    # Just list the columns
    print("Columns in final scouting dataframe:")
    for col in df.columns:
        print("-", col)

if __name__ == "__main__":
    run()
