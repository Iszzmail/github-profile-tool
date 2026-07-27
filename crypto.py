import requests

# def get_top_coins(limit):
#     # GET https://api.coingecko.com/api/v3/coins/markets
#     # params: vs_currency=usd, order=market_cap_desc, per_page=limit, page=1
#     # No auth header needed
#     # Return the list of coins
#     data = requests.get("https://api.coingecko.com/api/v3/coins/markets",params={"vs_currency":"usd","order":"market_cap_desc","per_page":limit})
#     a = data.json()
#     return a

# def get_top_coins(limit):
#     try:
#         response = requests.get(
#             "https://api.coingecko.com/api/v3/coins/markets",
#             params={"vs_currency": "usd", "order": "market_cap_desc", "per_page": limit}
#         )
#         # your job:
#         # 1. if status_code == 200 → return response.json()
#         # 2. else → print the error code, return None
#         if response.status_code==200:
#             return response.json()
#         else:
#             print(response.status_code)
#             return None
#     except Exception as e:
#         print(f"Request failed: {e}")
#         return None

# def display_coins(coins):
#      # Loop through coins
#      # Print rank, name, price, market cap
#      # This function is ALLOWED to print (it's a display function)
#      for i in coins:
#           print(f"{i['name']}, {i['current_price']}, {i['market_cap']}, ")


# # --- main ---
# showcoins = get_top_coins(5)
# if showcoins:
#     display_coins(showcoins)
# else:
#     print("Could not fetch coins.")

# weather API

def get_weather(city):
    try:
        # response = requests.get(
        #      "https://api.coingecko.com/api/v3/coins/markets",
        #      params={"vs_currency": "usd", "order": "market_cap_desc", "per_page": limit}
        #  )
        response = requests.get("https://api.sather.com/currentll",params={'q':city})
        if response.status_code==200:
            data = response.json()
            return data
        else:
            print(f"API error: {response.status_code}")
            return None
    except Exception as e:
        print(f"Error is {e}")
        return None


a = get_weather("dsdsdwd")
if a:
    print(a)
else:
    print("Could not get weather.")