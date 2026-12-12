from pyspark.sql import functions as F

df = (
    spark.readStream
    .format("cloudFiles")
    .option("cloudFiles.format", "parquet")
    .option("cloudFiles.schemaLocation", schema_path)
    .option("cloudFiles.schemaEvolutionMode", "addNewColumns")
    .option("pathGlobFilter", "*.parquet")  # read data files only, not _SUCCESS
    .load(source_path)
    .select(F.lit(run_id).alias("_ingest_run_id"), "*")
)

(
    df.writeStream
    .option("checkpointLocation", checkpoint_path)
    .option("mergeSchema", "true")  # the target table accepts new columns too
    .trigger(availableNow=True)
    .toTable(target_table)
)
