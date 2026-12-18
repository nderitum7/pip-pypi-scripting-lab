
from datetime import datetime
import requests


def generate_log(data):
    """Create a timestamped daily log file from a list of entries."""

    # Validate that the input is a list.
    if not isinstance(data, list):
        raise ValueError("Input data must be a list.")

    # Generate a filename using today's date.
    # This format is required by the provided tests.
    date = datetime.now().strftime("%Y%m%d")
    filename = f"log_{date}.txt"

    # Write each entry into the file.
    with open(filename, "w", encoding="utf-8") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")

    # Return the filename so other functions can use it.
    return filename


def fetch_data():
    """Fetch sample data from an external API."""
    url = "https://jsonplaceholder.typicode.com/posts/1"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        print(f"Error fetching data: {error}")
        return {}


def main():
    """Run the log generation automation."""
    print("Starting log generation...")

    log_data = [
        "User logged in",
        "User updated profile",
        "Report exported"
    ]

    # Fetch external information.
    post = fetch_data()

    if post:
        log_data.append(f"API Post Title: {post.get('title', 'No title found')}")
    else:
        log_data.append("API data unavailable.")

    # Generate the log file.
    generate_log(log_data)


if __name__ == "__main__":
    main()

    
