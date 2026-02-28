"""
Beginner example: Microsoft Graph authentication flow with MSAL.

This script demonstrates client credential authentication for app-only access.
It is intentionally simple for lab learning and uses placeholder values.
"""

import os
import sys

import requests
from msal import ConfidentialClientApplication


def get_access_token() -> str:
    tenant_id = os.getenv("AZURE_TENANT_ID", "your-tenant-id")
    client_id = os.getenv("AZURE_CLIENT_ID", "your-client-id")
    client_secret = os.getenv("AZURE_CLIENT_SECRET", "your-client-secret")

    authority = f"https://login.microsoftonline.com/{tenant_id}"
    scopes = ["https://graph.microsoft.com/.default"]

    app = ConfidentialClientApplication(
        client_id=client_id,
        client_credential=client_secret,
        authority=authority,
    )

    token_result = app.acquire_token_for_client(scopes=scopes)
    access_token = token_result.get("access_token")

    if not access_token:
        error = token_result.get("error_description", "Unknown authentication error.")
        raise RuntimeError(f"Token request failed: {error}")

    return access_token


def call_graph_me(token: str) -> dict:
    # For app-only auth, '/users' is a better sample than '/me'.
    url = "https://graph.microsoft.com/v1.0/users?$top=1"
    headers = {"Authorization": f"Bearer {token}"}

    response = requests.get(url, headers=headers, timeout=30)
    response.raise_for_status()
    return response.json()


def main() -> int:
    try:
        token = get_access_token()
        data = call_graph_me(token)
        first_user = data.get("value", [{}])[0]
        print("Graph authentication successful.")
        print(f"Sample user object id: {first_user.get('id', 'N/A')}")
        return 0
    except Exception as exc:  # noqa: BLE001 - beginner-friendly broad handling
        print(f"Error: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
