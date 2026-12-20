from datetime import datetime, timezone
import os

import requests

USERNAME = os.getenv("GITHUB_USERNAME", "TinoJp")
TOKEN = os.getenv("GITHUB_TOKEN")
HEADERS = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"


def get_profile():
    response = requests.get(f"https://api.github.com/users/{USERNAME}", headers=HEADERS, timeout=30)
    response.raise_for_status()
    return response.json()


def get_repositories():
    repos = []
    page = 1
    while page <= 10:
        response = requests.get(
            f"https://api.github.com/users/{USERNAME}/repos",
            headers=HEADERS,
            params={"per_page": 100, "page": page, "sort": "updated"},
            timeout=30,
        )
        response.raise_for_status()
        batch = response.json()
        if not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return repos


def get_yearly_contributions():
    if not TOKEN:
        return None
    query = """
    query($login: String!, $from: DateTime!, $to: DateTime!) {
      user(login: $login) {
        contributionsCollection(from: $from, to: $to) {
          contributionCalendar { totalContributions }
        }
      }
    }
    """
    now = datetime.now(timezone.utc)
    start = now.replace(year=now.year - 1)
    variables = {
        "login": USERNAME,
        "from": start.isoformat(),
        "to": now.isoformat(),
    }
    response = requests.post(
        "https://api.github.com/graphql",
        headers=HEADERS,
        json={"query": query, "variables": variables},
        timeout=30,
    )
    response.raise_for_status()
    data = response.json()
    if "errors" in data:
        return None
    return data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]


def elapsed_since(start):
    now = datetime.now(timezone.utc)
    years = now.year - start.year
    months = now.month - start.month
    days = now.day - start.day
    if days < 0:
        months -= 1
        days += 30
    if months < 0:
        years -= 1
        months += 12
    def plural(value, unit):
        return f"{value} {unit}{'' if value == 1 else 's'}"
    return f"{plural(years, 'year')}, {plural(months, 'month')}, {plural(days, 'day')}"


def format_number(value):
    return f"{value:,}"


def update_svg(filename, values):
    import xml.etree.ElementTree as ET

    ET.register_namespace("", "http://www.w3.org/2000/svg")

    tree = ET.parse(filename)
    root = tree.getroot()
    for element in root.iter():
        element_id = element.attrib.get("id")
        if element_id in values:
            element.text = str(values[element_id])
    tree.write(filename, encoding="utf-8", xml_declaration=True)


def main():
    profile = get_profile()
    repos = get_repositories()
    stars = sum(repo.get("stargazers_count", 0) for repo in repos)
    contributions = get_yearly_contributions()

    created = datetime.strptime(profile["created_at"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)

    values = {
        "uptime_data": elapsed_since(created),
        "repo_data": format_number(profile.get("public_repos", len(repos))),
        "star_data": format_number(stars),
        "follower_data": format_number(profile.get("followers", 0)),
        "contribution_data": format_number(contributions) if contributions is not None else "83+",
    }

    update_svg("dark_mode.svg", values)
    update_svg("light_mode.svg", values)


if __name__ == "__main__":
    main()
