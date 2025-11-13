import argparse
import logging
from pathlib import Path
import pandas as pd
from data_fetcher import fetch_data
from validator import clean_data
from logger_setup import setup_logger


def main():
    parser = argparse.ArgumentParser(description="API Data Fetcher CLI")

    parser.add_argument("--source", required=True, help="API source URL")
    parser.add_argument("--format", choices=["json", "parquet"], default="json", help="Output format")
    parser.add_argument("--limit", type=int, default=100, help="Limit number of records")
    parser.add_argument("--outdir", default="output", help="Output directory")

    args = parser.parse_args()

    # Setup logger
    logger = setup_logger()

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    logger.info(f"Fetching data from {args.source}")
    data = fetch_data(args.source, args.limit)

    if not data:
        logger.error("No data fetched. Exiting.")
        return

    logger.info("Cleaning data...")
    df_clean, dropped = clean_data(pd.DataFrame(data))

    logger.info(f"Dropped {dropped} invalid rows.")
    summary = {
        "total_rows": len(data),
        "valid_rows": len(df_clean),
        "dropped_rows": dropped,
        "format": args.format,
    }

    # Save outputs
    clean_file = outdir / f"clean_data.{args.format}"
    summary_file = outdir / "summary_report.json"

    if args.format == "json":
        df_clean.to_json(clean_file, orient="records", lines=True)
    else:
        df_clean.to_parquet(clean_file)

    pd.DataFrame([summary]).to_json(summary_file, indent=2)
    logger.info(f"Files saved to {outdir.resolve()}")


if __name__ == "__main__":
    main()
