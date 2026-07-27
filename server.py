from typing import Any

from mcp.server.fastmcp import FastMCP

from src.jira_client import JiraClient


mcp = FastMCP("Rahul Jira MCP")


@mcp.tool()
def get_jira_issue(issue_key: str) -> dict[str, Any]:
    """
    Fetch the details of a Jira issue using an issue key such as SCRUM-1.
    """
    client = JiraClient()
    issue = client.get_issue(issue_key.strip().upper())
    fields = issue["fields"]

    assignee = fields.get("assignee")
    reporter = fields.get("reporter")
    priority = fields.get("priority")

    return {
        "key": issue.get("key"),
        "summary": fields.get("summary"),
        "description": fields.get("description"),
        "status": fields.get("status", {}).get("name"),
        "issue_type": fields.get("issuetype", {}).get("name"),
        "priority": priority.get("name") if priority else None,
        "assignee": assignee.get("displayName") if assignee else None,
        "reporter": reporter.get("displayName") if reporter else None,
        "created": fields.get("created"),
        "updated": fields.get("updated"),
    }


if __name__ == "__main__":
    mcp.run()