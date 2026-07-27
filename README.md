# Jira MCP Server

A custom MCP (Model Context Protocol) server built using Python that allows Claude Code to interact with Jira Cloud.

## Features

- Connect to Jira Cloud using REST APIs
- Fetch Jira issue details
- MCP tool integration with Claude Code
- Environment variable based configuration

## Tech Stack

- Python
- MCP SDK
- Requests
- python-dotenv

## Project Structure

```
jira-mcp/
│
├── src/
│   └── jira_client.py
│
├── server.py
├── test_jira.py
├── .env
├── .gitignore
└── README.md
```

## Setup

Create a virtual environment

```bash
python -m venv .venv
```

Activate

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run

```bash
python server.py
```