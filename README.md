# Turborate

This is a project where we use the pandas framework to create a rating system for a gaming id based on stats obtained in a closed setting like a college, generally used to get the relative strength of a local environment[cite: 18].

## Technical Flow

### 1. INPUT
The data collected in the form of a CSV or converted directly from Google Forms[cite: 18].

### 2. CSV FILTERING
Normally we do not expect incorrect values, but in case the general population is mediocre and there are a few outlying good players, we will use capping via the interquartile method[cite: 18]. In this manner, the rating of the population does not get squished and the outlying player is not removed[cite: 18].

*Note: To manage this issue, an ML model could be utilized to remove unnecessary statpadding (This will be added later on if possible).*[cite: 18]

### 3. MATHEMATICAL MODEL
The core of the rating system is based on simple mathematics: we use a percentile ranking system which is highly effective in such closed environment rating systems[cite: 18].

However, the mean of the distinctive values cannot be taken directly as it harms the total nature (e.g., 100 experience and 0 finishing will get a better total than a player with 60–40 of the same stats, but the stats of finishing cannot be ignored in this manner)[cite: 18].

Thus, we use a weighted mean system in place of a basic mean[cite: 18]. The weightage follows the **FACIEF** pattern[cite: 18]:
- **Finishing:** related to kills
- **Clutch:** related to KD
- **Assists:** related to avg damage
- **Survival (Game IQ):** related to avg time in matches
- **Experience:** related to matches
- **Form:** related to current season

### 4. Weighted Mean and Export
The weights are given as[cite: 18]:
**30 - 20 - 15 - 15 - 10 - 10**[cite: 18]

### 5. TURBORATING
Return a CSV document that can be used for team distribution / prediction scenarios[cite: 18].

---

## Engineering & Refactoring Updates

- **Modular Pipeline Architecture:** Encapsulated the loose notebook cells into a reusable, parameter-driven function (`compute_turborate`) compatible with automated execution and pipeline integration.
- **Two-Sided Winsorization:** Added explicit lower-bound clipping (`np.where(clean_df[metric] < lower_bound, ...)`) alongside upper-bound capping, ensuring consistent mathematical IQR bounds across all distribution tails.
- **Iterative Loop Elimination:** Refactored repetitive manual quantile computations into a unified column-iteration loop, eliminating redundant assignments.
- **Export Consistency:** Standardized the final file export to CSV format (`.to_csv`) to resolve the previous notebook discrepancy where `.to_json()` wrote to a file named `"TURBO.csv"`[cite: 18].
- **Memory Safety:** Applied defensive copying (`.copy()`) post-null drop to prevent `SettingWithCopyWarning` triggers during in-place Series modifications.

I would make a website as soon I gain the skills not just AI slop.  
_________________________________________________________________________ 