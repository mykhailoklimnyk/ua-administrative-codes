# %% [markdown]
# # Explore UA Administrative Codes Dataset with DuckDB
#
# Analyze the Ukrainian administrative-territorial codes dataset using DuckDB SQL.
# Covers both KOATUU (legacy) and KATOTTG (current) datasets.
# Run interactively in VS Code (Ctrl+Shift+P → "Run Cell") or as a script.
#
# DuckDB reads Parquet natively — no pandas needed for queries.

# %%
import duckdb

# DuckDB reads Parquet directly — fast and efficient
con = duckdb.connect()

con.sql("SELECT COUNT(*) AS total_koatuu_records FROM 'koatuu.parquet'").show()
con.sql("SELECT COUNT(*) AS total_katottg_records FROM 'katottg.parquet'").show()
con.sql("DESCRIBE SELECT * FROM 'koatuu.parquet'").show()

# %% [markdown]
# ## Records per hierarchy level (KOATUU)

# %%
con.sql("""
    SELECT
        level,
        COUNT(*) AS records
    FROM 'koatuu.parquet'
    GROUP BY level
    ORDER BY level
""").show()

# %% [markdown]
# ## Records per hierarchy level (KATOTTG)

# %%
con.sql("""
    SELECT
        level,
        COUNT(*) AS records
    FROM 'katottg.parquet'
    GROUP BY level
    ORDER BY level
""").show()

# %% [markdown]
# ## Settlement categories (KOATUU)

# %%
con.sql("""
    SELECT
        category,
        category_name,
        COUNT(*) AS records
    FROM 'koatuu.parquet'
    WHERE category IS NOT NULL AND category != ''
    GROUP BY category, category_name
    ORDER BY records DESC
""").show()

# %% [markdown]
# ## Settlement categories (KATOTTG)

# %%
con.sql("""
    SELECT
        category,
        category_name,
        COUNT(*) AS records
    FROM 'katottg.parquet'
    WHERE category IS NOT NULL AND category != ''
    GROUP BY category, category_name
    ORDER BY records DESC
""").show()

# %% [markdown]
# ## Top 10 regions by number of settlements (KOATUU)

# %%
con.sql("""
    SELECT
        region,
        COUNT(*) AS settlements
    FROM 'koatuu.parquet'
    WHERE level = 4
    GROUP BY region
    ORDER BY settlements DESC
    LIMIT 10
""").show()

# %% [markdown]
# ## Cities (М) in KOATUU

# %%
con.sql("""
    SELECT code, name, region, district
    FROM 'koatuu.parquet'
    WHERE category = 'М'
    ORDER BY name
    LIMIT 20
""").show()

# %% [markdown]
# ## Cities (М) in KATOTTG

# %%
con.sql("""
    SELECT code, name, region, district
    FROM 'katottg.parquet'
    WHERE category = 'М'
    ORDER BY name
    LIMIT 20
""").show()

# %% [markdown]
# ## Hierarchy traversal: children of a given code (KOATUU)

# %%
PARENT_CODE = "8000000000"  # Kyiv

con.sql(f"""
    SELECT code, name, level, category, category_name
    FROM 'koatuu.parquet'
    WHERE parent_code = '{PARENT_CODE}'
    ORDER BY code
""").show()

# %% [markdown]
# ## Full-text search by name (KOATUU)

# %%
QUERY = "Львів"

con.sql(f"""
    SELECT code, name, level, region, category_name
    FROM 'koatuu.parquet'
    WHERE name ILIKE '%{QUERY}%'
    ORDER BY level, name
    LIMIT 20
""").show()

# %% [markdown]
# ## Full-text search by name (KATOTTG)

# %%
con.sql(f"""
    SELECT code, name, level, region, category_name
    FROM 'katottg.parquet'
    WHERE name ILIKE '%{QUERY}%'
    ORDER BY level, name
    LIMIT 20
""").show()

# %% [markdown]
# ## Districts within a region (KOATUU)

# %%
REGION = "Львівська область"

con.sql(f"""
    SELECT code, name, level
    FROM 'koatuu.parquet'
    WHERE region = '{REGION}' AND level = 2
    ORDER BY name
""").show()

# %% [markdown]
# ## Export query result to Parquet / CSV

# %%
# Export all KOATUU cities to a separate Parquet file
con.sql("""
    COPY (
        SELECT code, name, region, district
        FROM 'koatuu.parquet'
        WHERE category = 'М'
    ) TO 'cities_koatuu.parquet' (FORMAT PARQUET, COMPRESSION SNAPPY)
""")
print("Exported cities_koatuu.parquet")

# %% [markdown]
# ## Cross-tabulation: categories x levels (KOATUU)

# %%
con.sql("""
    PIVOT (
        SELECT level, category, COUNT(*) AS cnt
        FROM 'koatuu.parquet'
        WHERE category IS NOT NULL AND category != ''
        GROUP BY level, category
    )
    ON category
    USING SUM(cnt)
    ORDER BY level
""").show()

# %% [markdown]
# ## Compare record counts between KOATUU and KATOTTG

# %%
con.sql("""
    SELECT 'KOATUU' AS dataset, level, COUNT(*) AS records
    FROM 'koatuu.parquet'
    GROUP BY level
    UNION ALL
    SELECT 'KATOTTG' AS dataset, level, COUNT(*) AS records
    FROM 'katottg.parquet'
    GROUP BY level
    ORDER BY dataset, level
""").show()
