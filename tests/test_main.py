import subprocess


def test_cli_help():
    result = subprocess.run(
        ["python", "main.py", "--help"], capture_output=True, text=True)
    assert "API Data Fetcher CLI" in result.stdout
