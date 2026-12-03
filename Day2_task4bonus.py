
import requests
import time

def safe_get(url):

    for attempt in range(1, 4):

        try:
            print(f"Attempt {attempt}")

            response = requests.get(url, timeout=5)

            response.raise_for_status()

            return response

        except requests.exceptions.Timeout:

            print("Request timed out")

            if attempt < 3:
                print("Retrying...")
                time.sleep(1)

        except requests.exceptions.ConnectionError:

            print("Connection error occurred")
            break

        except requests.exceptions.HTTPError as e:

            print("HTTP error:", e)
            break

    print("Maximum retries reached")
    return None


# Example usage
response = safe_get("https://httpbin.org/delay/10")

if response:
    print("Request successful!")