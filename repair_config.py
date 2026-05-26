import json
import subprocess
import os

# Define the standard naming convention and tools based on the servers we use
# GitLab: @modelcontextprotocol/server-gitlab -> provides 'gitlab_' tools
# Jira: @modelcontextprotocol/server-jira -> provides 'jira_' tools
# AWS: awslabs/aws-api-mcp-server & awslabs/aws-iac-mcp-server -> provide 'mcp_aws-api_' and 'mcp_aws-iac_' tools

NEW_ALLOWED = [
    # Core Gemini CLI tools
    "read_file", "grep_search", "glob", "run_shell_command", "write_file", 
    "replace", "list_directory", "ask_user", "update_topic", "invoke_agent", 
    "enter_plan_mode", "activate_skill", "google_web_search", "web_fetch",
    
    # AWS API
    "mcp_aws-api_call_aws",
    "mcp_aws-api_suggest_aws_commands",
    
    # AWS IAC
    "mcp_aws-iac_validate_cloudformation_template",
    "mcp_aws-iac_check_cloudformation_template_compliance",
    "mcp_aws-iac_search_cdk_documentation",
    "mcp_aws-iac_search_cloudformation_documentation",
    "mcp_aws-iac_search_cdk_samples_and_constructs",
    "mcp_aws-iac_cdk_best_practices",
    "mcp_aws-iac_read_iac_documentation_page",
    "mcp_aws-iac_troubleshoot_cloudformation_deployment",
    "mcp_aws-iac_get_cloudformation_deploy_validation_instructions",

    # Jira (@modelcontextprotocol/server-jira uses 'jira_' prefix)
    "jira_get_issue",
    "jira_search",
    "jira_create_issue",
    "jira_update_issue",
    "jira_add_comment",
    "jira_get_transitions",
    "jira_list_projects",
    "jira_get_project",
    
    # GitLab (@modelcontextprotocol/server-gitlab uses 'gitlab_' prefix)
    "gitlab_list_projects",
    "gitlab_get_project",
    "gitlab_list_merge_requests",
    "gitlab_create_merge_request",
    "gitlab_create_issue",
    "gitlab_list_issues",
    "gitlab_get_issue",
    "gitlab_get_merge_request",
    "gitlab_get_merge_request_changes",
    "gitlab_get_merge_request_diffs"
]

def audit_config():
    path = '.gemini/settings.json'
    with open(path, 'r') as f:
        config = json.load(f)

    # 1. Standardize Servers
    # We will stick to the official MCP servers which are more stable
    config['mcpServers'] = {
        "aws-api": {
            "command": "uvx",
            "args": ["awslabs.aws-api-mcp-server@latest"],
            "env": { "AWS_REGION": "us-east-1" }
        },
        "aws-iac": {
            "command": "uvx",
            "args": ["awslabs.aws-iac-mcp-server@latest"],
            "env": { "FASTMCP_LOG_LEVEL": "ERROR" }
        },
        "gitlab": {
            "command": "npx",
            "args": ["-y", "@modelcontextprotocol/server-gitlab"],
            "env": {
                "GITLAB_PERSONAL_ACCESS_TOKEN": config['mcpServers']['gitlab']['env']['GITLAB_PERSONAL_ACCESS_TOKEN'],
                "GITLAB_API_URL": "https://gitlab.com/api/v4"
            }
        },
        "jira": {
            "command": "npx",
            "args": ["-y", "@modelcontextprotocol/server-jira"],
            "env": {
                "JIRA_URL": config['mcpServers']['jira']['env']['JIRA_URL'],
                "JIRA_USERNAME": config['mcpServers']['jira']['env']['JIRA_USERNAME'],
                "JIRA_API_TOKEN": config['mcpServers']['jira']['env']['JIRA_API_TOKEN']
            }
        }
    }

    # 2. Standardize Allowed Tools
    config['tools']['allowed'] = NEW_ALLOWED

    # 3. Security
    config['security'] = {
        "enablePermanentToolApproval": True,
        "autoAddToPolicyByDefault": True
    }

    with open(path, 'w') as f:
        json.dump(config, f, indent=2)
    
    print("Config updated successfully.")

if __name__ == "__main__":
    audit_config()
