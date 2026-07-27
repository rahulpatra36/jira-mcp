from pprint import pprint

from src.jira_client import JiraClient


client = JiraClient()

print("Fetching SCRUM-1...\n")

issue = client.get_issue("SCRUM-1")
fields = issue["fields"]

pprint(
    {
        "key": issue["key"],
        "summary": fields.get("summary"),
        "status": fields.get("status", {}).get("name"),
        "issue_type": fields.get("issuetype", {}).get("name"),
        "priority": (
            fields.get("priority", {}).get("name")
            if fields.get("priority")
            else None
        ),
    }
)