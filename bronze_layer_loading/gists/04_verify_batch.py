def verify_batch(batch_path: str) -> None:
    files = {f.name for f in dbutils.fs.ls(batch_path)}

    if "_SUCCESS" not in files:
        raise RuntimeError(f"No success file in {batch_path}. Batch not ready.")

    # The success file lists every data file the source wrote for this batch
    with open(f"{batch_path}/_SUCCESS") as f:
        expected = {line.strip() for line in f if line.strip()}
    missing = expected - files

    if missing:
        raise RuntimeError(f"Batch {batch_path} is incomplete. Missing: {sorted(missing)}")
