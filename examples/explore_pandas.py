# %% [markdown]
# # Explore UA Administrative Codes Dataset with Pandas
#
# Basic exploration of the Ukrainian administrative-territorial codes dataset.
# Covers both KOATUU (legacy) and KATOTTG (current) datasets.
# Run interactively in VS Code (Ctrl+Shift+P → "Run Cell") or as a script.

# %%
import pandas as pd

# Load KOATUU from Parquet (recommended)
df = pd.read_parquet("koatuu.parquet")

# Or from CSV (always read code/parent_code as strings!)
# df = pd.read_csv("koatuu.csv", dtype={"code": str, "parent_code": str})

print(f"Total KOATUU records: {len(df):,}")
print(f"Columns: {list(df.columns)}")
df.head(10)

# %% [markdown]
# ## Load KATOTTG dataset

# %%
df_katottg = pd.read_parquet("katottg.parquet")

# Or from CSV:
# df_katottg = pd.read_csv("katottg.csv", dtype={"code": str, "parent_code": str})

print(f"Total KATOTTG records: {len(df_katottg):,}")
print(f"Columns: {list(df_katottg.columns)}")
df_katottg.head(10)

# %% [markdown]
# ## Overview by hierarchy level

# %%
level_stats = (
    df.groupby("level")
    .agg(
        count=("code", "size"),
        categories=("category", lambda x: x.nunique()),
    )
)
level_stats

# %% [markdown]
# ## Settlement categories

# %%
category_stats = (
    df[df["category"].notna() & (df["category"] != "")]
    .groupby(["category", "category_name"])
    .agg(count=("code", "size"))
    .sort_values("count", ascending=False)
    .reset_index()
)
category_stats

# %% [markdown]
# ## Regions (oblasts)

# %%
regions = (
    df[df["level"] == 1][["code", "name"]]
    .sort_values("name")
    .reset_index(drop=True)
)
print(f"Total regions: {len(regions)}")
regions

# %% [markdown]
# ## Settlements per region

# %%
settlements_per_region = (
    df[df["level"] == 4]
    .groupby("region")
    .size()
    .sort_values(ascending=False)
    .reset_index(name="settlements")
)
settlements_per_region.head(10)

# %% [markdown]
# ## Navigate the hierarchy tree

# %%
def get_children(df: pd.DataFrame, parent: str) -> pd.DataFrame:
    """Get direct children of a given code."""
    return df[df["parent_code"] == parent][["code", "name", "level", "category_name"]].reset_index(drop=True)


def get_ancestors(df: pd.DataFrame, code: str) -> list[dict]:
    """Walk up the hierarchy from a given code to root."""
    path = []
    current = df[df["code"] == code]
    while not current.empty:
        row = current.iloc[0]
        path.append({"code": row["code"], "name": row["name"], "level": row["level"]})
        parent = row.get("parent_code", "")
        if pd.isna(parent) or parent == "":
            break
        current = df[df["code"] == parent]
    return list(reversed(path))


# Example: children of Kyiv oblast (KOATUU)
kyiv_children = get_children(df, "8000000000")
print("Children of Kyiv (KOATUU):")
kyiv_children

# %% [markdown]
# ## Search by name

# %%
query = "Львів"
matches = df[df["name"].str.contains(query, case=False, na=False)][
    ["code", "name", "level", "region", "category_name"]
].head(20)
print(f"Found {len(matches)} KOATUU matches for '{query}':")
matches

# %% [markdown]
# ## Search KATOTTG by name

# %%
matches_katottg = df_katottg[df_katottg["name"].str.contains(query, case=False, na=False)][
    ["code", "name", "level", "region", "category_name"]
].head(20)
print(f"Found {len(matches_katottg)} KATOTTG matches for '{query}':")
matches_katottg

# %% [markdown]
# ## Compare KOATUU vs KATOTTG record counts by level

# %%
koatuu_by_level = df.groupby("level").size().rename("koatuu")
katottg_by_level = df_katottg.groupby("level").size().rename("katottg")
comparison = pd.concat([koatuu_by_level, katottg_by_level], axis=1).fillna(0).astype(int)
print("Records by level — KOATUU vs KATOTTG:")
comparison
