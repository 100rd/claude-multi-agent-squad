import json
import requests
import os

with open('.gemini/settings.json') as f:
    config = json.load(f)

# Test GitLab
gitlab_token = config['mcpServers']['gitlab']['env']['GITLAB_PERSONAL_ACCESS_TOKEN']
gitlab_res = requests.get('https://gitlab.com/api/v4/user', headers={'PRIVATE-TOKEN': gitlab_token})
print(f"GitLab status: {gitlab_res.status_code}")

# Test Jira
jira_url = config['mcpServers']['jira']['env']['JIRA_URL']
jira_user = config['mcpServers']['jira']['env']['JIRA_USERNAME']
jira_token = config['mcpServers']['jira']['env']['JIRA_API_TOKEN']
jira_res = requests.get(f"{jira_url}/rest/api/2/myself", auth=(jira_user, jira_token))
print(f"Jira status: {jira_res.status_code}")
