import os
from typing import Any

import requests
from dotenv import load_dotenv
from requests.auth import HTTPBasicAuth

load_dotenv()


class JiraClient:
    def __init__(self) -> None:
        self.base_url = os.getenv("JIRA_BASE_URL", "").rstrip("/")
        self.email = os.getenv("JIRA_EMAIL", "")
        self.api_token = os.getenv("JIRA_API_TOKEN", "")

        if not self.base_url:
            raise ValueError("JIRA_BASE_URL is missing in .env")

        if not self.email:
            raise ValueError("JIRA_EMAIL is missing in .env")

        if not self.api_token:
            raise ValueError("JIRA_API_TOKEN is missing in .env")

        self.auth = HTTPBasicAuth(self.email, self.api_token)

        self.headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

    def _get(self, endpoint: str) -> dict[str, Any]:
        """
        Internal helper to perform GET requests to Jira.
        """

        url = f"{self.base_url}{endpoint}"

        print("\n========== JIRA REQUEST ==========")
        print("URL        :", url)
        print("User       :", self.email)

        response = requests.get(
            url,
            headers=self.headers,
            auth=self.auth,
            timeout=30,
        )

        print("Status Code:", response.status_code)
        print("Response:")
        print(response.text)
        print("==================================\n")

        if response.status_code == 401:
            raise PermissionError(
                "Authentication failed. Check JIRA_EMAIL and JIRA_API_TOKEN."
            )

        if response.status_code == 403:
            raise PermissionError(
                "Permission denied. Your account does not have access."
            )

        if response.status_code == 404:
            raise ValueError("Requested Jira resource was not found.")

        response.raise_for_status()

        return response.json()

    def test_connection(self) -> dict[str, Any]:
        """
        Verify authentication by calling /myself
        """
        return self._get("/rest/api/3/myself")

    def get_issue(self, issue_key: str) -> dict[str, Any]:
        """
        Get issue by key.
        Example: SCRUM-1
        """
        return self._get(f"/rest/api/3/issue/{issue_key}")

    def search_issues(self, jql: str = "ORDER BY created DESC") -> dict[str, Any]:
        """
        Search issues using JQL.
        """

        url = f"{self.base_url}/rest/api/3/search"

        params = {
            "jql": jql,
            "maxResults": 10,
        }

        print("\n========== JIRA SEARCH ==========")
        print("URL:", url)
        print("JQL:", jql)

        response = requests.get(
            url,
            headers=self.headers,
            auth=self.auth,
            params=params,
            timeout=30,
        )

        print("Status Code:", response.status_code)
        print(response.text)
        print("=================================\n")

        response.raise_for_status()

        return response.json()