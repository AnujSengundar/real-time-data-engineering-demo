def write_to_parquet(df, output_path: str):
    return (
        df.writeStream.format("parquet")
        .option("path", output_path)
        .option("checkpointLocation", "./checkpoints")
        .outputMode("append")
        .start()
    )
