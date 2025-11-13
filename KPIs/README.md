# 🌍 Automation & ETL Project

This project demonstrates **three automation scripts** built with Python for:

1. **API integration**
2. **File processing**
3. **Mini ETL pipeline (CSV → Transform → JSON/Parquet)**

The dataset used is [`country_full.csv`](https://wsform.com/knowledgebase/sample-csv-files/),
a multi-column file containing **country names, codes, and regions**.

---

## 📁 Project Structure

```
automation_project/
├── api_integration.py
├── country_full.csv
├── etl_script.py
├── file_processing.py
├── README.md
└── requirements.txt
```

---

## ⚙️ Setup Instructions

### 1️⃣ Create Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate

```

### 2️⃣ Install Dependencies

```bash
pip install pandas requests pyarrow
```

add the requirment in txt file

```bash
 pip freeze > requirements.txt
```

---

## 🚀 Scripts Overview

### **1. API Integration (`api_integration.py`)**

Fetches data from the [JSONPlaceholder ](https://jsonplaceholder.typicode.com/comments)
and saves the response in JSON format.

**Usage:**

```bash
python api_integration.py --url https://jsonplaceholder.typicode.com/comments --output data_output.json
```

(--output)\* is optional

**Output:**

- `data_output.json` – API response saved locally

---

### **2. File Processing (`file_processing.py`)**

Reads `country_full.csv`, filters by region, and adds derived columns.

**Usage:**

```bash
python file_processing.py --input country_full.csv --output file_country_processed.csv
```

(--output)\* is optional

**Features:**

- Filters countries by region (e.g., Europe, Asia)
- Adds a `name_length` column (length of each country name)

**Output:**

- `file_country_processed.csv`

---

### **3. Mini ETL (`mini_etl.py`)**

Performs a simple ETL pipeline:

- Extract: reads CSV
- Transform: uppercases names, shortens region names
- Load: exports as JSON and Parquet

**Usage:**

```bash
python mini_etl.py --input country_full.csv --json etl_countries.json --parquet etl_countries.parquet
```

(--json and --parquet)\* are optional

**Output:**

- `etl_countries.json`
- `etl_countries.parquet`

---

## 🧠 Example Transformations

| Step              | Input Column | Output Column  | Example               |
| ----------------- | ------------ | -------------- | --------------------- |
| Uppercase names   | `name`       | `name`         | "Algeria" → "ALGERIA" |
| Short region code | `region`     | `region_short` | "Europe" → "EUR"      |
| Add name length   | `name`       | `name_length`  | "Germany" → 7         |

---

## 🧩 Requirements

- Python 3.8+
- pandas
- requests
- pyarrow

Install all dependencies via:

```bash
pip install -r requirements.txt
```

---

## Verification

1. api_integration execution

   - execution:

     ![api_integration execution](images/api_integration.png)

   - output:

     ![api_integration output](images/api_integration_output.png)

2. file_processing execution

   - execution:

     ![file_processing execution](images/file_processing_exec.png)

   - output:

     ![file_processing output](images/file_processing_output.png)

3. etl_script execution

    - execution:

    ![etl_script execution](images/etl_script_exec.png)

    - output:

    ![etl_script output](images/etl_script_output.png)
