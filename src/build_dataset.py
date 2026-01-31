import pandas as pd

def build_match_dataset(df):
    matches = []

    for season in df["season"].unique():
        season_df = df[df["season"] == season]

        for gw in sorted(season_df["gameweek"].unique()):
            if gw == 1:
                continue

            curr = season_df[season_df["gameweek"] == gw]
            prev = season_df[season_df["gameweek"] == gw - 1]

            merged = curr.merge(
                prev,
                on="name",
                suffixes=("", "_prev")
            )

            merged["points_delta"] = (
                merged["points"] - merged["points_prev"]
            )

            merged["result"] = merged["points_delta"].map(
                {3: 1, 1: 0, 0: -1}
            )

            matches.append(merged)

    return pd.concat(matches, ignore_index=True)
