import requests
import json

# class InterfaceService:
#     def __init__(self) -> None:
#         pass

#     def get

if __name__ == "__main__":
    print("Hello World")
    api_url = "https://data.gov.sg/api/action/datastore_search?resource_id=d_8b84c4ee58e3cfc0ece0d773c8ca6abc"

    try:
        response = requests.get(api_url)
        print(response.status_code)

        if response.status_code != 200:
            print("API issue!")
            # raise API error

        data = response.json()
        print(data.keys())
        print(data["result"].keys())
        print(data["result"])

    except Exception as ex:
        print(ex)
