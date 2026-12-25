import json
import requests
import sys

def main():
    api = "ac8674bc9b4954f147495e554a60b16a5d6ca9c3cbf42b9f7bc2aa69c522c8cd"
    web = f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={api}"
    response = requests.get(web)
    dic = response.json()
    print(json.dumps(response.json(), indent = 2))

    if len(sys.argv) < 2:
        sys.exit("Missing command-line argument")

    try:
        arg = sys.argv[1]
        arg = int(arg)
    except ValueError:
        sys.exit("Command line argument is not a number")

    price = float((dic["data"])["priceUsd"])
    final = float(price*arg)
    print(f"${final}")
main()