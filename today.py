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
    created = datetime.strptime(profile["created_at"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    values = {"uptime_data": elapsed_since(created)}

    update_svg("dark_mode.svg", values)
    update_svg("light_mode.svg", values)


if __name__ == "__main__":
    main()
