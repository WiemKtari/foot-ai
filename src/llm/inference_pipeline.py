import pandas as pd
from pathlib import Path
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline
from src.llm.prompt_formatter import build_player_prompt

MODEL_NAME = "mistralai/Mistral-7B-v0.1"
DATA_PATH = Path("data/processed/final_scouting_df_selected.csv")
OUTPUT_PATH = Path("data/processed/final_scouting_reports.csv")

def run():
    # Load data
    df = pd.read_csv(DATA_PATH)

    # Load model
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForCausalLM.from_pretrained(MODEL_NAME, device_map="auto")
    pipe = pipeline("text-generation", model=model, tokenizer=tokenizer, max_new_tokens=500)

    # Generate reports
    reports = []
    for idx, row in df.iterrows():
        prompt = build_player_prompt(row.to_dict())
        report = pipe(prompt)[0]["generated_text"]
        reports.append(report)

    # Save reports
    df["generated_report"] = reports
    df.to_csv(OUTPUT_PATH, index=False)
    print(f"Saved scouting reports to {OUTPUT_PATH}")

if __name__ == "__main__":
    run()
