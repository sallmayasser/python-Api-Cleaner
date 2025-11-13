#!/usr/bin/env python3

import argparse
import logging
import requests
import json
from pathlib import Path

logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")


def fetch_api_data(url):
    logging.info(f"Fetching data from {url}")
    response = requests.get(url)
    try:
        response.raise_for_status()
    except requests.HTTPError as e:
        logging.error(f"HTTP error occurred: {e}")
        return None
    logging.info("Data fetched successfully")
    return response.json()


def save_data(data, output_file):
    output_path = Path(output_file)
    logging.info(f"Saving data to {output_path}")
    with output_path.open("w") as f:
        json.dump(data, f, indent=4)
    logging.info("Save complete")


def main():
    parser = argparse.ArgumentParser(description="API Integration Script")


    parser.add_argument("--url", required=True, help="API source URL")
    parser.add_argument("--output", default="data.json",
                        help="Output JSON file")
    args = parser.parse_args()

    data = fetch_api_data(args.url)
    if data is not None:
        save_data(data, args.output)
    else:
        logging.error("No data to save")


if __name__ == "__main__":
    main()
