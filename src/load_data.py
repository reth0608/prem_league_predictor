import pandas as pd
from pathlib import Path
import re

def load_league_tables(base_dir):
    records = []
    base_path = Path(base_dir)

    for season_dir in sorted(base_path.iterdir()):
        if not season_dir.is_dir():
            continue

        season = season_dir.name.replace("gameweek_", "")

        for csv_file in season_dir.glob("*.csv"):
            match = re.search(r"gameweek_(\d+)", csv_file.stem)
            if not match:
                continue

            gameweek = int(match.group(1))

            df = pd.read_csv(csv_file)
            df.columns = df.columns.str.lower()

            df["season"] = season
            df["gameweek"] = gameweek
            records.append(df)

    full_df = pd.concat(records, ignore_index=True)

    full_df = full_df.sort_values(
        ["season", "gameweek", "position"]
    ).reset_index(drop=True)

    return full_df
