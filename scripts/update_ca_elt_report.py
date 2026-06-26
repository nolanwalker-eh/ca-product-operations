#!/usr/bin/env python3
"""
Update the weekly CA ELT report (Confluence Live Doc) and DM a Slack link.

Usage:
  python3 scripts/update_ca_elt_report.py --atlassian-email <email> --atlassian-token <token> --slack-token <xoxb-token>
  python3 scripts/update_ca_elt_report.py --atlassian-email <email> --atlassian-token <token> --slack-token <xoxb-token> --dry-run

How to get an Atlassian API token:
  https://id.atlassian.com/manage-profile/security/api-tokens (e.g. the "CA Roadmap" token)

How to get the Slack bot token:
  Your existing xoxb-... bot token (must have chat:write scope).
"""

import argparse
import base64
import sys
from datetime import date, timedelta
from html import escape

import requests

ATLASSIAN_BASE = "https://employmenthero.atlassian.net"
CONFLUENCE_SPACE_ID = "3502769329"  # CP3 — Canada Product
CONFLUENCE_PARENT_ID = "4919853451"  # folder the weekly reports live under
JIRA_SEARCH_URL = f"{ATLASSIAN_BASE}/rest/api/3/search/jql"
CONFLUENCE_PAGES_URL = f"{ATLASSIAN_BASE}/wiki/api/v2/pages"
SLACK_USER_ID = "U04HCVCBGN8"

COL_WIDTHS = [138, 166, 594, 185, 226, 484]
RAG_ORDER = {"at risk": 0, "off track": 1, "on track": 2, "": 3}

CXP_BASE = 'type NOT IN (Epic) AND project IN (CXP) AND "Product Family[Dropdown]" = "CX - Canada"'
CXP_OPEN = f'{CXP_BASE} AND status NOT IN ("Done", "Waiting on Support/Customer")'
CXP_WAITING = f'{CXP_BASE} AND status = "Waiting on Support/Customer"'

PRIORITY_MAP = {"P0": "Highest", "P1": "High", "P2": "Medium", "P3": "Low", "P4": "Lowest"}
PRIORITY_LABELS = [
    ("total", "Total Active Issues"),
    ("P0", "🔴 P0"),
    ("P1", "🟠 P1"),
    ("P2", "🔵 P2"),
    ("P3", "🟢 P3"),
    ("P4", "⚪ P4"),
    ("waiting", "⏳ Waiting on Support/Customer"),
]
ROAD_FIELDS = ["summary", "status", "duedate", "customfield_25749", "customfield_11561"]


def atlassian_headers(email: str, token: str) -> dict:
    creds = base64.b64encode(f"{email}:{token}".encode()).decode()
    return {"Authorization": f"Basic {creds}", "Content-Type": "application/json", "Accept": "application/json"}


def slack_headers(token: str, cookie_d: str) -> dict:
    return {
        "Authorization": f"Bearer {token}",
        "Cookie": f"d={cookie_d}",
        "Content-Type": "application/json; charset=utf-8",
    }


def get_date_windows() -> dict:
    today = date.today()
    this_week_start = today - timedelta(days=today.weekday())
    this_week_end = this_week_start + timedelta(days=6)
    last_week_start = this_week_start - timedelta(days=7)
    last_week_end = this_week_start - timedelta(days=1)
    return {
        "this_week_start": this_week_start.isoformat(),
        "this_week_end": this_week_end.isoformat(),
        "last_week_start": last_week_start.isoformat(),
        "last_week_end": last_week_end.isoformat(),
    }


def next_friday() -> str:
    today = date.today()
    days_ahead = 4 - today.weekday()
    if days_ahead <= 0:
        days_ahead += 7
    return (today + timedelta(days=days_ahead)).isoformat()


def jira_search(jql: str, fields: str, headers: dict) -> list:
    results, page_token = [], None
    while True:
        params = {"jql": jql, "maxResults": 100, "fields": fields}
        if page_token:
            params["nextPageToken"] = page_token
        resp = requests.get(JIRA_SEARCH_URL, headers=headers, params=params, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        issues = data.get("issues", [])
        results.extend(issues)
        page_token = data.get("nextPageToken")
        if data.get("isLast", True) or not page_token:
            break
    return results


def jira_count(jql: str, headers: dict) -> int:
    # The newer /search/jql endpoint dropped the "total" field — count by paginating key-only results.
    return len(jira_search(jql, fields="key", headers=headers))


def fetch_cxp_data(headers: dict, windows: dict) -> dict:
    tw_s, tw_e = windows["this_week_start"], windows["this_week_end"]
    lw_s, lw_e = windows["last_week_start"], windows["last_week_end"]
    rows = {}

    rows["total"] = {
        "current": jira_count(CXP_OPEN, headers),
        "created_tw": jira_count(f'{CXP_BASE} AND created >= "{tw_s}" AND created <= "{tw_e}"', headers),
        "completed_tw": jira_count(f'{CXP_BASE} AND status = "Done" AND resolutiondate >= "{tw_s}" AND resolutiondate <= "{tw_e}"', headers),
        "created_lw": jira_count(f'{CXP_BASE} AND created >= "{lw_s}" AND created <= "{lw_e}"', headers),
        "completed_lw": jira_count(f'{CXP_BASE} AND status = "Done" AND resolutiondate >= "{lw_s}" AND resolutiondate <= "{lw_e}"', headers),
    }

    for label, priority in PRIORITY_MAP.items():
        pbase = f'{CXP_BASE} AND priority = "{priority}"'
        popen = f'{CXP_OPEN} AND priority = "{priority}"'
        rows[label] = {
            "current": jira_count(popen, headers),
            "created_tw": jira_count(f'{pbase} AND created >= "{tw_s}" AND created <= "{tw_e}"', headers),
            "completed_tw": jira_count(f'{pbase} AND status = "Done" AND resolutiondate >= "{tw_s}" AND resolutiondate <= "{tw_e}"', headers),
            "created_lw": jira_count(f'{pbase} AND created >= "{lw_s}" AND created <= "{lw_e}"', headers),
            "completed_lw": jira_count(f'{pbase} AND status = "Done" AND resolutiondate >= "{lw_s}" AND resolutiondate <= "{lw_e}"', headers),
        }

    rows["waiting"] = {
        "current": jira_count(CXP_WAITING, headers),
        "created_tw": jira_count(f'{CXP_WAITING} AND created >= "{tw_s}" AND created <= "{tw_e}"', headers),
        "completed_tw": jira_count(f'{CXP_BASE} AND status = "Done" AND resolutiondate >= "{tw_s}" AND resolutiondate <= "{tw_e}"', headers),
        "created_lw": jira_count(f'{CXP_WAITING} AND created >= "{lw_s}" AND created <= "{lw_e}"', headers),
        "completed_lw": jira_count(f'{CXP_BASE} AND status = "Done" AND resolutiondate >= "{lw_s}" AND resolutiondate <= "{lw_e}"', headers),
    }
    return rows


def rag_value(issue: dict) -> str:
    rag_field = issue["fields"].get("customfield_25749")
    if isinstance(rag_field, dict):
        return rag_field.get("value") or ""
    return rag_field or ""


def rag_sort_key(issue: dict) -> tuple:
    rag_raw = rag_value(issue).lower().strip()
    rag_rank = 3
    for key, rank in RAG_ORDER.items():
        if key and key in rag_raw:
            rag_rank = rank
            break
    due = issue["fields"].get("duedate") or "9999-99-99"
    return (rag_rank, due)


def fetch_road_items(product_family: str, headers: dict) -> list:
    jql = (
        f'project = ROAD AND "Product Family[Dropdown]" = "{product_family}" '
        f'AND status NOT IN ("Done (RM)", "Backlog (RM)", "PLANNED-LATER") ORDER BY duedate ASC'
    )
    issues = jira_search(jql, ",".join(ROAD_FIELDS), headers)
    return sorted(issues, key=rag_sort_key)


def status_macro(title: str, colour: str) -> str:
    return (
        '<ac:structured-macro ac:name="status" ac:schema-version="1">'
        f'<ac:parameter ac:name="title">{escape(title)}</ac:parameter>'
        f'<ac:parameter ac:name="colour">{colour}</ac:parameter>'
        "</ac:structured-macro>"
    )


def cxp_table_html(rows: dict) -> str:
    cxp_cols = [127] * 6
    colgroup = "<colgroup>" + "".join(f'<col style="width: {pw}.0px;" />' for pw in cxp_cols) + "</colgroup>"
    headers_row = ["Metric", "Current Open", "Created This Week", "Completed This Week", "Created Last Week", "Completed Last Week"]
    header_row = "<tr>" + "".join(f"<th><p>{h}</p></th>" for h in headers_row) + "</tr>"

    body_rows = []
    for key, label in PRIORITY_LABELS:
        r = rows[key]
        cells = [
            f"<p>{escape(label)}</p>",
            f"<p><strong>{r['current']}</strong></p>",
            f"<p>{r['created_tw']}</p>",
            f"<p>{r['completed_tw']}</p>",
            f"<p>{r['created_lw']}</p>",
            f"<p>{r['completed_lw']}</p>",
        ]
        body_rows.append("<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>")

    return (
        f'<table data-table-width="762" data-layout="default">{colgroup}'
        f"<tbody>{header_row}{''.join(body_rows)}</tbody></table>"
    )


def rag_lozenge(rag_raw: str) -> str:
    low = (rag_raw or "").lower()
    if "at risk" in low:
        return status_macro("At risk", "Red")
    if "off track" in low:
        return status_macro("Off track", "Yellow")
    if "on track" in low:
        return status_macro("On track", "Green")
    return ""


def due_date_html(due_str: str) -> str:
    if not due_str:
        return "<p />"
    days_out = (date.fromisoformat(due_str) - date.today()).days
    if days_out >= 7:
        return f"<p>{escape(due_str)}</p>"
    colour = "#FF8B00" if days_out > 2 else "#DE350B"  # amber / red
    return f'<p><span style="color: {colour};">{escape(due_str)}</span></p>'


def road_table_html(issues: list) -> str:
    w = COL_WIDTHS
    colgroup = "<colgroup>" + "".join(f'<col style="width: {pw}.0px;" />' for pw in w) + "</colgroup>"
    headers_row = ["RAG", "Key", "Title", "Status", "Target Date", "PO Update"]
    header_row = "<tr>" + "".join(f"<th><p>{h}</p></th>" for h in headers_row) + "</tr>"

    body_rows = []
    for issue in issues:
        f = issue["fields"]
        key = issue["key"]
        rag_html = rag_lozenge(rag_value(issue))
        cells = [
            f"<p>{rag_html}</p>" if rag_html else "<p />",
            f'<p><a href="{ATLASSIAN_BASE}/browse/{escape(key)}">{escape(key)}</a></p>',
            f"<p>{escape(f.get('summary') or '')}</p>",
            f"<p>{status_macro(f['status']['name'], 'Blue')}</p>",
            due_date_html(f.get("duedate") or ""),
            "<p />",
        ]
        body_rows.append("<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>")

    return f'<table data-layout="full-width">{colgroup}<tbody>{header_row}{"".join(body_rows)}</tbody></table>'


def build_body(report_date: str, cxp_rows: dict, eos_issues: list, humi_issues: list) -> str:
    return "".join([
        "<h2>CXP Summary</h2>",
        f"<p><em>Last updated: {escape(report_date)}</em></p>",
        cxp_table_html(cxp_rows),
        "<h2>eOS Roadmap</h2>",
        road_table_html(eos_issues),
        "<h2>Humi Roadmap</h2>",
        road_table_html(humi_issues),
    ])


def create_confluence_page(body: str, report_date: str, headers: dict) -> dict:
    payload = {
        "spaceId": CONFLUENCE_SPACE_ID,
        "status": "current",
        "title": f"CA ELT Update {report_date}",
        "parentId": CONFLUENCE_PARENT_ID,
        "body": {"representation": "storage", "value": body},
    }
    resp = requests.post(CONFLUENCE_PAGES_URL, headers=headers, json=payload, timeout=30)
    resp.raise_for_status()
    return resp.json()


def send_slack_dm(report_date: str, page_url: str, headers: dict) -> None:
    open_resp = requests.post(
        "https://slack.com/api/conversations.open",
        headers=headers,
        json={"users": SLACK_USER_ID},
        timeout=30,
    )
    open_resp.raise_for_status()
    open_data = open_resp.json()
    if not open_data.get("ok"):
        raise RuntimeError(f"Slack error (conversations.open): {open_data.get('error')}")
    channel_id = open_data["channel"]["id"]

    resp = requests.post(
        "https://slack.com/api/chat.postMessage",
        headers=headers,
        json={"channel": channel_id, "text": f":bar_chart: CA ELT report created for *{report_date}*\n{page_url}"},
        timeout=30,
    )
    resp.raise_for_status()
    data = resp.json()
    if not data.get("ok"):
        raise RuntimeError(f"Slack error: {data.get('error')}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Update the weekly CA ELT Confluence report and DM a Slack link")
    parser.add_argument("--atlassian-email", required=True)
    parser.add_argument("--atlassian-token", required=True)
    parser.add_argument("--slack-token", required=True)
    parser.add_argument("--slack-cookie-d", required=True)
    parser.add_argument("--dry-run", action="store_true", help="Build the report but skip writing to Confluence/Slack")
    args = parser.parse_args()

    jira_hdrs = atlassian_headers(args.atlassian_email, args.atlassian_token)
    windows = get_date_windows()
    report_date = next_friday()

    print(f"Generating report dated {report_date}...", file=sys.stderr)
    print("Fetching CXP data...", file=sys.stderr)
    cxp_rows = fetch_cxp_data(jira_hdrs, windows)

    print("Fetching eOS roadmap...", file=sys.stderr)
    eos_issues = fetch_road_items("CX - Canada", jira_hdrs)

    print("Fetching Humi roadmap...", file=sys.stderr)
    humi_issues = fetch_road_items("CX - Humi", jira_hdrs)

    body = build_body(report_date, cxp_rows, eos_issues, humi_issues)

    if args.dry_run:
        print(body)
        print(f"\n[dry-run] Would create a new Confluence page titled 'CA ELT Update {report_date}' and DM Slack user {SLACK_USER_ID}", file=sys.stderr)
        return

    print("Creating Confluence page...", file=sys.stderr)
    page = create_confluence_page(body, report_date, jira_hdrs)
    page_url = ATLASSIAN_BASE + "/wiki" + page["_links"]["webui"]

    print("Sending Slack DM...", file=sys.stderr)
    send_slack_dm(report_date, page_url, slack_headers(args.slack_token, args.slack_cookie_d))

    print(f"Done: {page_url}", file=sys.stderr)


if __name__ == "__main__":
    main()
