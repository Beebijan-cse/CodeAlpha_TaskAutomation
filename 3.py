import os
import re
import requests
from html import unescape
from urllib.parse import urlparse

OUTPUT_FILE = "page_title.txt"


def extract_title(html_content):
    match = re.search(
        r"<title[^>]*>(.*?)</title>",
        html_content,
        re.IGNORECASE | re.DOTALL
    )

    if match:
        return unescape(match.group(1)).strip()

    return None


def get_url():
    url = input("Enter website URL: ").strip()

    if not url:
        raise ValueError("URL cannot be empty.")

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed_url = urlparse(url)

    if not parsed_url.netloc or "." not in parsed_url.netloc:
        raise ValueError("Please enter a valid website URL.")

    return url


def scrape_title():
    try:
        url = get_url()

        print("\nFetching webpage...")

        response = requests.get(
            url,
            timeout=10,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        response.raise_for_status()

        title = extract_title(response.text)

        if not title:
            print("No title found on this webpage.")
            return

        folder = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(folder, OUTPUT_FILE)

        with open(file_path, "w", encoding="utf-8") as file:
            file.write(f"Webpage Title: {title}\n")
            file.write(f"Website URL: {url}\n")

        print("\nTitle extracted successfully!")
        print("Webpage Title:", title)
        print("Website URL:", url)
        print("Saved to:", file_path)

    except ValueError as error:
        print("Input Error:", error)

    except requests.exceptions.Timeout:
        print("Error: Website request timed out.")

    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the website.")

    except requests.exceptions.HTTPError as error:
        print("HTTP Error:", error)

    except requests.exceptions.RequestException as error:
        print("Request Error:", error)

    except OSError as error:
        print("File Error:", error)


if __name__ == "__main__":
    scrape_title()