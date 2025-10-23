#!/usr/bin/env python3
import json
def parse_scan(scan_file):
    with open(scan_file) as f:
        data = json.load(f)
    # find high severity
    high = [v for v in data.get('vulnerabilities', []) if v.get('cvss',0) >= 7.0]
    return high

def create_jira_ticket(vuln):
    # Mock function - replace with real Jira API integration
    print(f"Creating Jira ticket for {vuln['id']} - {vuln['title']} (cvss={vuln['cvss']})")

if __name__ == '__main__':
    import sys
    if len(sys.argv) < 2:
        print("Usage: parse_and_ticket.py <scan_result.json>")
        sys.exit(1)
    issues = parse_scan(sys.argv[1])
    for i in issues:
        create_jira_ticket(i)
