from dotenv import load_dotenv
import os

load_dotenv()

print(os.getenv("JIRA_BASE_URL"))
print(os.getenv("JIRA_EMAIL"))
print(os.getenv("JIRA_API_TOKEN"))