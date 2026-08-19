import requests


GITHUB_USER_URL = "https://api.github.com/user"
GITHUB_OCTOCAT_URL = "https://api.github.com/users/octocat"




def create_auth_headers(api_key, auth_type):
    """Create authentication headers based on the requested auth type."""

    if not api_key:
        raise ValueError("API key cannot be empty")

    if auth_type == "bearer":
        return{
            "Authorization": f"Bearer {api_key}"
            }

    if auth_type == "api-key":
        
    
        return{
            "X-API=key": api_key
            }
    raise ValueError("Unsupported authentication")


def main():
    try:
        user_response = requests.get(
            GITHUB_USER_URL,
            timeout=10
            )


        print(f"/user status: {user_response.status_code}")

    except requests.RequestException as error:
            print(f"Request failed: {error}")
            return

    try:
        octocat_response = requests.get(
            GITHUB_OCTOCAT_URL,
            timeout=10
            )

        print(f"/users/octocat status: {octocat_response.status_code}")

    except requests.RequestException as error:
            print(f"Request failed: {error}")
            return
    bearer_headers = create_auth_headers(
        "example-key",
        "bearer"
        )
    api_key_headers = create_auth_headers(
        "example-key",
        "api-key"
        )

    print(f"Bearer header: {bearer_headers}")

    print(f"API-key headers: {api_key_headers}")



if __name__ == "__main__":
    main()



         
