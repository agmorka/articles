rescued_rows = (
    spark.table(target_table)
    .filter(F.col("_ingest_run_id") == run_id)
    .filter(F.col("_rescued_data").isNotNull())
    .count()
)

if rescued_rows > 0:
    raise RuntimeError(f"{rescued_rows} rows with rescued data in {target_table}")
