#!/usr/bin/env python3
import argparse
import logging
import pandas as pd
from pathlib import Path

logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")


def etl_process(input_file, json_output, parquet_output):
    """Mini ETL: CSV → transform → JSON + Parquet"""
    logging.info(f"Loading CSV: {input_file}")
    df = pd.read_csv(input_file)

    # Transformation: uppercase names, shorten region names
    df["name"] = df["name"].str.upper()
    df["region_short"] = df["region"].str[:3].str.upper()

    logging.info("Transformations complete.")

    # Save as JSON
    df.to_json(json_output, orient="records", lines=True)
    logging.info(f"JSON saved to {json_output}")

    # Save as Parquet
    df.to_parquet(parquet_output, index=False)
    logging.info(f"Parquet saved to {parquet_output}")


def main():
    parser = argparse.ArgumentParser(
        description="Mini ETL: CSV → JSON & Parquet")
    parser.add_argument(
        "--input", required=True, help="Input CSV file")
    parser.add_argument("--json", default="etl_countries.json",
                        help="Output JSON file")
    parser.add_argument(
        "--parquet", default="etl_countries.parquet", help="Output Parquet file")
    args = parser.parse_args()

    etl_process(args.input, args.json, args.parquet)


if __name__ == "__main__":
    main()
