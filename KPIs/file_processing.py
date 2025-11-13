#!/usr/bin/env python3

import argparse
import logging
import pandas as pd
from pathlib import Path

logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")


def process_file(input_file, output_file):
    input_path = Path(input_file)
    logging.info(f"Reading CSV file: {input_path}")
    df = pd.read_csv(input_path)

    logging.info("Preview of data:")
    logging.info(df.head())

    # Example processing: filter to only countries in region “Europe”
    if "region" in df.columns:
        logging.info("Filtering rows where region == 'Europe'")
        df = df[df["region"] == "Europe"]
    else:
        logging.warning("'region' column not found; skipping filter")

    # # Add a new column: name length (if present)
    if "name" in df.columns:
        df["name_length"] = df["name"].apply(len)
    else:
        logging.warning("'name' column not found; skipping new column")

    output_path = Path(output_file)
    logging.info(f"Saving processed CSV to: {output_path}")
    df.to_csv(output_path, index=False)
    logging.info("File processing completed")


def main():
    parser = argparse.ArgumentParser(description="CSV File Processing Script")

    parser.add_argument("--input", required=True,
                        help="Input CSV file")
    parser.add_argument("--output", default="file_country_processed.csv",
                        help="Output CSV file")
    args = parser.parse_args()

    process_file(args.input, args.output)


if __name__ == "__main__":
    main()
