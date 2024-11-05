import webbrowser
from http.server import HTTPServer, BaseHTTPRequestHandler
import requests

# Configuration for OAuth
CLIENT_ID = "YOUR_CLIENT_ID"
AUTH_BASE_URL = "https://provider.com/oauth/authorize"
TOKEN_URL = "https://provider.com/oauth/token"
REDIRECT_URL = "http://localhost:8000/"


# User authorization and code exchange handler
class OAuthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"You may now close this window.")

        code = self.path.split("?code=")[1]
        # Exchange code for a token
        token_response = requests.post(
            TOKEN_URL, data={"code": code, "client_id": CLIENT_ID}, timeout=10
        )
        print("Access Token:", token_response.json()["access_token"])


def main() -> None:
    # Redirect user to the provider for authorization
    auth_url = f"{AUTH_BASE_URL}?response_type=code&client_id={CLIENT_ID}&redirect_uri={REDIRECT_URL}"
    webbrowser.open(auth_url)

    # Start a local server to handle the redirect
    httpd = HTTPServer(("localhost", 8000), OAuthHandler)
    httpd.handle_request()


if __name__ == "__main__":
    main()
