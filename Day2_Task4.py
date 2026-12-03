import requests
import os
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv("API_KEY")


# 1. Send API key through HTTP header
try:
    response = requests.get(
        "https://httpbin.org/headers",
        headers={"X-API-Key": API_KEY},
        timeout=5
    )

    response.raise_for_status()

    data = response.json()

    print("Server received key:",
          data["headers"].get("X-Api-Key"))

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error occurred")

except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)


# 2. Handle timeout (3 seconds)
try:
    response = requests.get(
        "https://httpbin.org/delay/10",
        timeout=3
    )

    response.raise_for_status()

except requests.exceptions.Timeout:
    print("Timeout after 3 seconds: please try again")

except requests.exceptions.ConnectionError:
    print("Connection error occurred")


# 3. Handle HTTP 500 error
try:
    response = requests.get(
        "https://httpbin.org/status/500",
        timeout=5
    )

    response.raise_for_status()

except requests.exceptions.HTTPError:
    print("Server error 500 handled")

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error occurred")


# 4. Parse nested JSON using .get()
try:
    response = requests.get(
        "https://httpbin.org/json",
        timeout=5
    )

    response.raise_for_status()

    data = response.json()

    # Access nested JSON
    slideshow = data.get("slideshow", {})

    title = slideshow.get("title")
    author = slideshow.get("author")
    slides = slideshow.get("slides", [])

    result = {
        "title": title,
        "author": author,
        "number_of_slides": len(slides)
    }

    # Save result to JSON file
    with open("result.json", "w") as file:
        json.dump(result, file, indent=4)

    print("JSON saved successfully")

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error occurred")

except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)
#RESULT.JSON:{"title": "Sample Slide Show","author": "Yours Truly","number_of_slides": 2}