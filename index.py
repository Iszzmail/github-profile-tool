# 2. Authenticate via OAuth2 Endpoint
auth_url = "https://api.zoominfo.com/oauth/token"

# The payload ONLY needs the grant type
auth_payload = {
    "grant_type": "client_credentials"
}

print("Authenticating...")

auth_response = requests.post(
    auth_url, 
    data=auth_payload, 
    auth=HTTPBasicAuth(client_id, client_secret)
)

if auth_response.status_code == 200:
    # Extract the token (OAuth endpoints return 'access_token', not 'jwt')
    token = auth_response.json().get("access_token")
    print("Authentication successful!\n")

    # 3. Make your API Call
    search_url = "https://api.zoominfo.com/search/company"
    
    search_payload = {"name": "bioMerieux"} 
    search_headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    search_response = requests.post(search_url, json=search_payload, headers=search_headers)
    print(search_response.json())

else:
    print(f"Failed: {auth_response.status_code} - {auth_response.text}")
    print(auth_response.text)