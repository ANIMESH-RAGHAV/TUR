# start from here
# What did i  learn from this project -(Well this isn't a complicated project just wanted to make something for my esports passion 
# just learning numpy and pandas and move towards ML )

import numpy as np
import pandas as pd
def compute_turborate(csv_path: str, output_path: str = "TURBO.csv") -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    clean_df = df.dropna().copy()

    metrics = [
        "KILLS",
        "KD",
        "AVG_DMG_BR",
        "AVG_TIME_IN_MATCHES",
        "MATCHES",
        "Current_kills",
    ]

    for metric in metrics:
        q25 = clean_df[metric].quantile(0.25)
        q75 = clean_df[metric].quantile(0.75)
        iqr = q75 - q25
        upper_bound = q75 + (1.5 * iqr)
        lower_bound = q25 - (1.5 * iqr)
        clean_df[metric] = np.where(
            clean_df[metric] > upper_bound, upper_bound, clean_df[metric]
        )
        clean_df[metric] = np.where(
            clean_df[metric] < lower_bound, lower_bound, clean_df[metric]
        )

    final_df = pd.DataFrame(index=clean_df.index)
    final_df["FINISHING"] = clean_df["KILLS"].rank(pct=True) * 100
    final_df["CLUTCH"] = clean_df["KD"].rank(pct=True) * 100
    final_df["ASSISTS"] = clean_df["AVG_DMG_BR"].rank(pct=True) * 100
    final_df["SURVIVAL"] = clean_df["AVG_TIME_IN_MATCHES"].rank(pct=True) * 100
    final_df["EXPERIENCE"] = clean_df["MATCHES"].rank(pct=True) * 100
    final_df["FORM"] = clean_df["Current_kills"].rank(pct=True) * 100

    final_df["TURBO_RATING"] = (
        final_df["FINISHING"] * 0.30
        + final_df["CLUTCH"] * 0.20
        + final_df["ASSISTS"] * 0.15
        + final_df["SURVIVAL"] * 0.15
        + final_df["EXPERIENCE"] * 0.10
        + final_df["FORM"] * 0.10
    )

    final_df.sort_values(by="TURBO_RATING", inplace=True, ascending=False)
    final_df.to_csv(output_path, index=True)
    return final_df


if __name__ == "__main__":
    compute_turborate("input.csv")