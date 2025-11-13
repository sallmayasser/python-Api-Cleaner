# API Data Fetcher & Cleaner

This Python application fetches data from an API, cleans it (removing invalid or negative values), and produces outputs in JSON or Parquet format. It also generates a summary report of dropped rows.

---

## Features

- Fetch data from any RESTful API.
- Configurable via CLI arguments:

  - `--source` : API URL
  - `--format` : Output format (`json` or `parquet`)
  - `--limit` : Number of records to fetch
  - `--outdir` : Output directory

- Rotating file logging (`logs/app.log`)
- Data cleaning:

  - Drop rows with missing values
  - Drop negative numeric values

- Produce two outputs:

  - Clean dataset
  - Summary report

- Unit tests using `pytest`

---

## Installation

1. Create a virtual environment and activate it:

```bash
python -m venv .venv
source .venv/bin/activate   # Linux/macOS

```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

### Basic CLI

```bash
python main.py \
    --source "https://dummyjson.com/products" \
    --format json \
    --limit 5 \
    --outdir output
```

- This fetches the first 5 products from the dummy API, cleans the data, and saves JSON files in the `output` folder.

---

### Example Output

**Cleaned Dataset (`output/cleaned_data.json`):**

```json
[
{"id":1,"title":"Essence Mascara Lash Princess","description":"The Essence Mascara Lash Princess is a popular mascara known for its volumizing and lengthening effects. Achieve dramatic lashes with this long-lasting and cruelty-free formula.","category":"beauty","price":9.99,"discountPercentage":10.48,"rating":2.56,"stock":99,...}
{"id":2,"title":"Eyeshadow Palette with Mirror","description":"The Eyeshadow Palette with Mirror offers a versatile range of eyeshadow shades for creating stunning eye looks. With a built-in mirror, it's convenient for on-the-go makeup application.","category":"beauty","price":19.99,"discountPercentage":18.19,"rating":2.86,"stock":34,...}
]
```

**Summary Report (`output/summary_report.txt`):**

```json
{
  "total_rows": {
    "0": 20
  },
  "valid_rows": {
    "0": 15
  },
  "dropped_rows": {
    "0": 5
  },
  "format": {
    "0": "json"
  }
}
```

---

### Logging

Logs are saved in `logs/app.log` and also printed to the console. Example:

```
2025-11-13 16:13:24,549 - INFO - Fetching data from https://dummyjson.com/products
2025-11-13 16:13:25,402 - INFO - Cleaning data...
2025-11-13 16:13:25,417 - INFO - Dropped 5 invalid rows.
2025-11-13 16:13:25,422 - INFO - Files saved to /home/salma/Documents/week2/output

```

---

### Unit Tests

Run the tests using pytest:

```bash
 python -m pytest tests/ -v
```

Example test included for `fetch_data()` and `clean_data()` functions.

---

### Screenshots

**1. CLI Execution:**

![CLI](images/cli_execution.png)

**2. Cleaned Data Output:**

![Cleaned Data](images/cleaned_data.png)

**3. Log File Example:**

![Logs](images/log_file.png)

**3. Unit test execution :**

![Logs](images/test_exec.png)

### Demo video 
<video height="700" width="1200" controls>
  <source src="images/Demo_video.mp4" type="video/mp4">
</video>

---

### Dummy data APIs

- Data needed to be cleaned

  https://dummyjson.com/products

- Clean data

  https://jsonplaceholder.typicode.com/comments
