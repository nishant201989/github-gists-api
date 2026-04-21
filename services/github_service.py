import requests

GITHUB_API_URL = "https://api.github.com/users/{}/gists"
TIMEOUT = 5  # seconds

def fetch_user_gists(username):
    try:
        response = requests.get(
            GITHUB_API_URL.format(username),
            timeout=TIMEOUT
        )

        # Explicit handling
        if response.status_code == 404:
            return {
                "error": "User not found",
                "details": f"No GitHub user exists with username '{username}'"
            }, 404

        elif response.status_code == 403:
            return {
                "error": "Rate limit exceeded",
                "details": "GitHub API rate limit hit. Try again later."
            }, 403

        # Catch all other non-200 responses
        elif response.status_code != 200:
            return {
                "error": "GitHub API error",
                "details": f"Unexpected status code: {response.status_code}"
            }, response.status_code

        # Success case
        gists = response.json()

        result = []
        for gist in gists:
            result.append({
                "id": gist.get("id"),
                "description": gist.get("description"),
                "url": gist.get("html_url"),
                "files": list(gist.get("files", {}).keys())
            })

        return result, 200

    except requests.exceptions.Timeout:
        return {
            "error": "Request timeout",
            "details": "GitHub API did not respond in time"
        }, 504

    except requests.exceptions.ConnectionError:
        return {
            "error": "Connection error",
            "details": "Failed to connect to GitHub API"
        }, 503

    except requests.exceptions.RequestException as e:
        return {
            "error": "Request failed",
            "details": str(e)
        }, 500

    except Exception as e:
        return {
            "error": "Internal server error",
            "details": str(e)
        }, 500