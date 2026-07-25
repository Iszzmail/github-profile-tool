import requests

def get_top_coins(limit):
    # GET https://api.coingecko.com/api/v3/coins/markets
    # params: vs_currency=usd, order=market_cap_desc, per_page=limit, page=1
    # No auth header needed
    # Return the list of coins
    data = requests.get("https://api.coingecko.com/api/v3/coins/markets",params={"vs_currency":"usd","order":"market_cap_desc","per_page":limit})
    a = data.json()
    return a

def display_coins(coins):
     # Loop through coins
     # Print rank, name, price, market cap
     # This function is ALLOWED to print (it's a display function)
     for i in coins:
          print(f"{i['name']}, {i['current_price']}, {i['market_cap']}, ")


# --- main ---
coins = get_top_coins(5)
display_coins(coins)