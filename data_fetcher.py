import requests
import logging


def fetch_data(api_url: str, limit: int = 100):
    logger = logging.getLogger()
    try:
        response = requests.get(api_url, timeout=10)
        response.raise_for_status()
        data = response.json()
        if isinstance(data, dict):
            # Try to detect nested data (e.g., {status: ..., results: [...]})
            if "products" in data:
                data = data["products"]
            elif "results" in data:
                data = data["results"]
           
        return data[:limit]
    except Exception as e:
        logger.error(f"Error fetching data: {e}")
        return []
