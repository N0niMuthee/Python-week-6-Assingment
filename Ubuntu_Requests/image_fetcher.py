import os
import requests
from urllib.parse import urlparse
from datetime import datetime
import hashlib

def fetch_images(urls):
    """
    Fetch multiple images from the given URLs, saving them into 'Fetched_Images'.
    Implements duplicate prevention, safe handling, and HTTP header checks.
    """

    print("\n Ubuntu Wisdom: 'I am because we are'")
    print("Fetching and sharing images responsibly...\n")

    # Create directory for storing images
    folder = "Fetched_Images"
    os.makedirs(folder, exist_ok=True)

    # Track downloaded hashes to prevent duplicates
    downloaded_hashes = set()

    for url in urls:
        url = url.strip()
        if not url:
            continue

        try:
            print(f"🔗 Connecting to: {url}")

            # Request the image with a timeout and headers
            headers = {"User-Agent": "UbuntuFetcher/1.0"}
            response = requests.get(url, stream=True, timeout=10, headers=headers)
            response.raise_for_status()  # Raise error for bad responses

            # Check content-type header before saving
            content_type = response.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                print(f" Skipping {url} (not an image, content-type: {content_type})")
                continue

            # Extract filename from URL or generate one
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)

            if not filename:
                filename = f"image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"

            filepath = os.path.join(folder, filename)

            # Calculate hash while downloading to avoid duplicates
            file_hash = hashlib.md5()
            with open(filepath, "wb") as f:
                for chunk in response.iter_content(1024):
                    f.write(chunk)
                    file_hash.update(chunk)

            digest = file_hash.hexdigest()

            # Check if duplicate
            if digest in downloaded_hashes:
                print(f" Duplicate detected: {filename}. Deleting duplicate file.")
                os.remove(filepath)
                continue

            downloaded_hashes.add(digest)
            print(f" Saved: {filepath}")

        except requests.exceptions.RequestException as e:
            print(f" Could not fetch {url}. Reason: {e}")

if __name__ == "__main__":
    print("Enter multiple image URLs separated by commas:")
    urls_input = input("URLs: ")
    urls = urls_input.split(",")
    fetch_images(urls)
