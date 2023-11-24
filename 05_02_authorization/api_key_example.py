import requests


def main() -> None:
    # Example API key (this is a dummy key for demonstration purposes)
    api_key = "YOUR_API_KEY"

    # The API endpoint that requires an API key
    url = "http://example.com/api/secure_data"

    # Include the API key in the header
    headers = {"Authorization": f"Bearer {api_key}"}

    response = requests.get(url, headers=headers, timeout=5)
    print("Response from the server:", response.text)


if __name__ == "__main__":
    main()
