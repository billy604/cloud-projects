import requests


def test_connection():
    # A free public API that suggests things to do
    url = "https://www.google.com"

    try:
        response = requests.get(url)
        # Check if the request was successful (Status Code 200)
        if response.status_code == 200:
            print("Success! Connected to the API.")
        else:
            print(f"Connected, but got an error code: {response.status_code}")
    except Exception as e:
        print(f"Something went wrong: {e}")


if __name__ == "__main__":
    test_connection()