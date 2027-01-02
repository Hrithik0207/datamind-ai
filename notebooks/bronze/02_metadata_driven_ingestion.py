# Databricks notebook source
# DBTITLE 1,Import libraries
import json
import uuid

from pyspark.sql import functions as F

# COMMAND ----------

# DBTITLE 1,Verify source files
source_path = "/Volumes/datamind_ai/landing/raw_files/"

display(dbutils.fs.ls(source_path))

# COMMAND ----------

# DBTITLE 1,Load configuration
config_path = source_path + "ingestion_config.json"

with open(config_path, "r") as file:
    config = json.load(file)

print("Catalog:", config["catalog"])
print("Total datasets:", len(config["datasets"]))

# COMMAND ----------

# DBTITLE 1,To read our first dataset
# MAGIC %skip
# MAGIC dataset = config["datasets"][0]
# MAGIC
# MAGIC file_path = config["source_path"] + dataset["file"]
# MAGIC
# MAGIC df = (
# MAGIC     spark.read
# MAGIC     .format(dataset["format"])
# MAGIC     .option("header", "true")
# MAGIC     .load(file_path)
# MAGIC )
# MAGIC
# MAGIC display(df.limit(5))

# COMMAND ----------

# DBTITLE 1,Add ingestion metadata
# MAGIC %skip
# MAGIC run_id = str(uuid.uuid4())
# MAGIC
# MAGIC df = (
# MAGIC     df.withColumn(
# MAGIC         "_ingestion_timestamp", F.current_timestamp()
# MAGIC     )
# MAGIC     .withColumn("_source_file", F.lit(file_path))
# MAGIC     .withColumn("_run_id", F.lit(run_id))
# MAGIC )
# MAGIC
# MAGIC display(df.limit(5))

# COMMAND ----------

# DBTITLE 1,Create the reusable function
def ingest_dataset(dataset, config, run_id):

    name = dataset["name"]
    file_format = dataset["format"]

    file_path = config["source_path"] + dataset["file"]

    target_table = (
        f"{config['catalog']}."
        f"{config['target_schema']}.{name}"
    )

    # Read source data
    reader = spark.read.format(file_format)

    if file_format == "csv":
        reader = reader.option("header", "true")

    df = reader.load(file_path)

    # Add technical metadata
    df = (
        df.withColumn(
            "_ingestion_timestamp", F.current_timestamp()
        )
        .withColumn("_source_file", F.lit(file_path))
        .withColumn("_run_id", F.lit(run_id))
    )

    # Initial full load
    df.write.format("delta").mode("overwrite").saveAsTable(
        target_table
    )

    print(f"Successfully loaded: {target_table}")

# COMMAND ----------

# DBTITLE 1,Test with one dataset
# MAGIC %skip
# MAGIC run_id = str(uuid.uuid4())
# MAGIC
# MAGIC ingest_dataset(
# MAGIC     config["datasets"][0],
# MAGIC     config,
# MAGIC     run_id
# MAGIC )

# COMMAND ----------

# DBTITLE 1,Verify the Bronze table
# MAGIC %skip
# MAGIC %sql
# MAGIC SELECT COUNT(*)
# MAGIC FROM datamind_ai.bronze.customers;

# COMMAND ----------

# MAGIC %skip
# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM datamind_ai.bronze.customers
# MAGIC LIMIT 5;

# COMMAND ----------

# DBTITLE 1,Execute all eight datasets
# MAGIC %skip
# MAGIC run_id = str(uuid.uuid4())
# MAGIC
# MAGIC results = []
# MAGIC
# MAGIC for dataset in config["datasets"]:
# MAGIC
# MAGIC     name = dataset["name"]
# MAGIC
# MAGIC     try:
# MAGIC         ingest_dataset(dataset, config, run_id)
# MAGIC
# MAGIC         results.append({
# MAGIC             "dataset": name,
# MAGIC             "status": "SUCCESS",
# MAGIC             "error_message": ""
# MAGIC         })
# MAGIC
# MAGIC     except Exception as e:
# MAGIC
# MAGIC         results.append({
# MAGIC             "dataset": name,
# MAGIC             "status": "FAILED",
# MAGIC             "error_message": str(e)
# MAGIC         })
# MAGIC
# MAGIC         print(f"Failed: {name} - {e}")
# MAGIC
# MAGIC display(spark.createDataFrame(results))

# COMMAND ----------

# MAGIC %skip
# MAGIC %sql
# MAGIC SHOW TABLES IN datamind_ai.bronze;

# COMMAND ----------

# DBTITLE 1,Create the audit table
# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS datamind_ai.audit.ingestion_logs (
# MAGIC     run_id STRING,
# MAGIC     dataset STRING,
# MAGIC     start_time TIMESTAMP,
# MAGIC     end_time TIMESTAMP,
# MAGIC     duration_seconds DOUBLE,
# MAGIC     status STRING,
# MAGIC     error_message STRING
# MAGIC )
# MAGIC USING DELTA;

# COMMAND ----------

# DBTITLE 1,Create a reusable logging function
from datetime import datetime, timezone

def log_execution(
    run_id, dataset, start_time,
    end_time, status, error_message=""
):

    duration = (end_time - start_time).total_seconds()

    log_data = [(
        run_id,
        dataset,
        start_time,
        end_time,
        duration,
        status,
        error_message
    )]

    columns = """
        run_id STRING,
        dataset STRING,
        start_time TIMESTAMP,
        end_time TIMESTAMP,
        duration_seconds DOUBLE,
        status STRING,
        error_message STRING
    """

    log_df = spark.createDataFrame(log_data, columns)

    log_df.write.format("delta").mode("append").saveAsTable(
        "datamind_ai.audit.ingestion_logs"
    )

# COMMAND ----------

# DBTITLE 1,Integrate logging into our ingestion pipeline
run_id = str(uuid.uuid4())

failed_datasets = []

for dataset in config["datasets"]:

    name = dataset["name"]
    start_time = datetime.now(timezone.utc)

    status = "SUCCESS"
    error_message = ""

    try:
        ingest_dataset(dataset, config, run_id)

    except Exception as e:
        status = "FAILED"
        error_message = str(e)
        failed_datasets.append(name)

    end_time = datetime.now(timezone.utc)

    log_execution(
        run_id,
        name,
        start_time,
        end_time,
        status,
        error_message
    )

if failed_datasets:
    raise RuntimeError(
        f"Failed datasets: {failed_datasets}"
    )

# COMMAND ----------

# DBTITLE 1,Verify the audit table
# MAGIC %skip
# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM datamind_ai.audit.ingestion_logs
# MAGIC ORDER BY start_time DESC;