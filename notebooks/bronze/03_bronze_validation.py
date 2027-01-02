# Databricks notebook source
# DBTITLE 1,Validate all eight Bronze tables
expected_counts = {
    "customers": 10000,
    "products": 20,
    "transactions": 500000,
    "campaigns": 100,
    "campaign_responses": 50000,
    "feedback": 10000,
    "customer_activity": 100000,
    "business_documents": 30
}

results = []

for table, expected in expected_counts.items():

    actual = spark.table(
        f"datamind_ai.bronze.{table}"
    ).count()

    results.append((
        table,
        expected,
        actual,
        actual - expected,
        "PASS" if actual == expected else "FAIL"
    ))

display(spark.createDataFrame(
    results,
    ["dataset", "expected_count", "actual_count",
     "difference", "status"]
))

assert all(r[4] == "PASS" for r in results), \
    "Bronze reconciliation failed"

# COMMAND ----------

import json

config_path = (
    "/Volumes/datamind_ai/landing/raw_files/"
    "ingestion_config.json"
)

with open(config_path, "r") as file:
    config = json.load(file)

# COMMAND ----------

# DBTITLE 1,Key reconciliation
results = []

for dataset in config["datasets"]:

    name = dataset["name"]
    pk = dataset["primary_key"]
    file_format = dataset["format"]

    file_path = config["source_path"] + dataset["file"]

    reader = spark.read.format(file_format)

    if file_format == "csv":
        reader = reader.option("header", "true")

    source_df = reader.load(file_path)

    target_df = spark.table(
        f"datamind_ai.bronze.{name}"
    )

    missing = source_df.join(
        target_df, pk, "left_anti"
    ).count()

    unexpected = target_df.join(
        source_df, pk, "left_anti"
    ).count()

    status = (
        "PASS" if missing == 0 and unexpected == 0
        else "FAIL"
    )

    results.append((
        name, missing, unexpected, status
    ))

display(spark.createDataFrame(
    results,
    ["dataset", "missing", "unexpected", "status"]
))

assert all(r[3] == "PASS" for r in results), \
    "Key reconciliation failed"

# COMMAND ----------

# DBTITLE 1,Create a reusable hashing function
from pyspark.sql import functions as F

def generate_row_hash(df, columns):

    return df.withColumn(
        "_row_hash",
        F.sha2(
            F.to_json(
                F.struct(*[F.col(c) for c in columns]),
                {"ignoreNullFields": "false"}
            ),
            256
        )
    )

# COMMAND ----------

# DBTITLE 1,Implement dynamic reconciliation
hash_results = []

for dataset in config["datasets"]:

    name = dataset["name"]
    file_format = dataset["format"]

    file_path = config["source_path"] + dataset["file"]

    reader = spark.read.format(file_format)

    if file_format == "csv":
        reader = reader.option("header", "true")

    source_df = reader.load(file_path)

    target_df = spark.table(
        f"datamind_ai.bronze.{name}"
    )

    business_columns = sorted(source_df.columns)

    source_hash = generate_row_hash(
        source_df, business_columns
    ).select("_row_hash")

    target_hash = generate_row_hash(
        target_df, business_columns
    ).select("_row_hash")

    missing = source_hash.exceptAll(target_hash).count()

    unexpected = target_hash.exceptAll(source_hash).count()

    status = (
        "PASS" if missing == 0 and unexpected == 0
        else "FAIL"
    )

    hash_results.append((
        name, missing, unexpected, status
    ))

display(spark.createDataFrame(
    hash_results,
    ["dataset", "missing_rows",
     "unexpected_rows", "status"]
))

assert all(r[3] == "PASS" for r in hash_results), \
    "Hash reconciliation failed"