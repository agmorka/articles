def run(source_name: str) -> None:
    config = read_metadata(source_name)  # control plane: what and where
    batches = discover(config)           # new batches, oldest first
    verify(batches)                      # fail if any batch is incomplete
    run_id = load(config)                # Auto Loader picks up only new files
    validate(config, run_id)             # fail if there is rescued data
    archive(batches)                     # move files out of the landing zone
