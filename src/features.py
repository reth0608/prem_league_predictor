def add_rolling_features(df, window=5):
    df = df.copy()

    metrics = [
        "points",
        "goals_for",
        "goals_against",
        "goal_difference",
    ]

    for m in metrics:
        df[f"{m}_rolling_{window}"] = (
            df.groupby("name")[m]
              .shift(1)              # 🔥 prevents leakage
              .rolling(window)
              .mean()
        )

    return df
