import argparse
import json
import os
import re
import time
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = "https://controller.lab.example.com:18445"
ROOT = Path(__file__).resolve().parent
OUT = ROOT / "screenshots"
OUT.mkdir(parents=True, exist_ok=True)
REPORT = ROOT / "08-Controller网页核验.json"


def main(launch):
    password = os.environ.get("EX374_CONTROLLER_PASSWORD")
    if not password:
        raise RuntimeError("Controller password was not supplied in the runtime environment")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(ignore_https_errors=True, locale="en-US", viewport={"width": 1600, "height": 1000})
        page = context.new_page()
        page.set_default_timeout(45000)

        def api(path):
            response = context.request.get(BASE + path, timeout=120000)
            if response.status != 200:
                raise AssertionError(f"API {path} returned {response.status}: {response.text()[:500]}")
            return response.json()

        def one(path, name):
            matches = [item for item in api(path).get("results", []) if item.get("name") == name]
            if len(matches) != 1:
                raise AssertionError(f"Expected one {name}, got {len(matches)}")
            return matches[0]

        def snap(name):
            page.screenshot(path=str(OUT / name), full_page=True)

        def go(path):
            page.goto(BASE + path, wait_until="domcontentloaded", timeout=120000)
            page.wait_for_timeout(4000)

        page.goto(BASE + "/#/login", wait_until="domcontentloaded", timeout=120000)
        user = page.locator("#pf-login-username-id")
        user.wait_for(state="visible", timeout=90000)
        user.fill("admin")
        page.locator("#pf-login-password-id").fill(password)
        page.locator('form[data-cy="login-form"] button').first.click()
        page.wait_for_url(re.compile(r"/#/(home|)"), timeout=120000)
        page.get_by_text("admin", exact=True).first.wait_for(state="visible", timeout=120000)
        auth_deadline = time.monotonic() + 120
        while time.monotonic() < auth_deadline:
            probe = context.request.get(BASE + "/api/v2/projects/?page_size=1", timeout=120000)
            if probe.status == 200:
                break
            page.wait_for_timeout(3000)
        else:
            raise AssertionError("Authenticated browser session did not become available to the API")
        print("CONTROLLER_BROWSER_LOGIN_OK")

        organizations = api("/api/v2/organizations/")["results"]
        default_org = next(item for item in organizations if item["name"] == "Default")
        credential_types = {item["id"]: item["name"] for item in api("/api/v2/credential_types/?page_size=200")["results"]}
        credentials = {item["name"]: item for item in api("/api/v2/credentials/?page_size=200")["results"]}
        projects = {item["name"]: item for item in api("/api/v2/projects/?page_size=200")["results"]}
        inventories = {item["name"]: item for item in api("/api/v2/inventories/?page_size=200")["results"]}
        ees = {item["name"]: item for item in api("/api/v2/execution_environments/?page_size=200")["results"]}
        templates = {item["name"]: item for item in api("/api/v2/job_templates/?page_size=200")["results"]}

        result = {"projects": [], "credentials": [], "inventories": [], "execution_environment": {}, "templates": [], "jobs": []}
        for name, url in [("DO374 copy file project", "https://git.lab.example.com/student/master_playbook"), ("DO374 user project", "https://git.lab.example.com/student/master_user")]:
            item = projects[name]
            assert item["status"] == "successful", item
            assert item["scm_type"] == "git" and item["scm_url"].rstrip(".git") == url, item
            assert item["organization"] == default_org["id"] and item["credential"] == credentials["Git Credential"]["id"], item
            result["projects"].append({"name": name, "status": item["status"], "url": item["scm_url"]})
        go("/#/projects")
        snap("14-projects.png")

        for name, kind in [("Git Credential", "Source Control"), ("host credential", "Machine")]:
            item = credentials[name]
            assert credential_types[item["credential_type"]] == kind, item
            assert item["organization"] == default_org["id"], item
            encrypted = [key for key, value in item.get("inputs", {}).items() if "password" in key and value == "$encrypted$"]
            assert "password" in item.get("inputs", {}) and item["inputs"]["password"] == "$encrypted$", name
            if name == "host credential":
                assert item["inputs"].get("become_method") == "sudo", name
            result["credentials"].append({"name": name, "type": kind, "encrypted_password_fields": encrypted})
        go("/#/credentials")
        snap("14-17-credentials.png")

        static = inventories["DO374 static inventory"]
        dynamic = inventories["DO374 dynamic inventory"]
        assert static["organization"] == default_org["id"] and dynamic["organization"] == default_org["id"]
        groups = {item["name"]: item for item in api(f"/api/v2/groups/?inventory={static['id']}&page_size=200")["results"]}
        hosts = {item["name"]: item for item in api(f"/api/v2/hosts/?inventory={static['id']}&page_size=200")["results"]}
        assert set(groups) == {"development", "testing"}, list(groups)
        assert set(hosts) == {"servera.lab.example.com", "serverb.lab.example.com"}, list(hosts)
        for hostname, group_name in [("servera.lab.example.com", "testing"), ("serverb.lab.example.com", "development")]:
            memberships = api(f"/api/v2/hosts/{hosts[hostname]['id']}/groups/?page_size=200")["results"]
            assert group_name in [group["name"] for group in memberships], (hostname, memberships)
        result["inventories"].append({"name": static["name"], "groups": sorted(groups), "hosts": sorted(hosts)})
        go("/#/inventories/inventory/2/hosts")
        snap("15-static-hosts.png")

        sources = api(f"/api/v2/inventory_sources/?inventory={dynamic['id']}&page_size=200")["results"]
        source = next(item for item in sources if item["name"] == "DO374 custom source")
        assert source["source"] == "scm" and source["source_project"] == projects["DO374 copy file project"]["id"], source
        assert source["source_path"] == "inventory.py" and source["update_on_launch"] is True, source
        result["inventories"].append({"name": dynamic["name"], "source": source["name"], "inventory_file": source["source_path"], "update_on_launch": True})
        go(f"/#/inventories/inventory/{dynamic['id']}/sources")
        snap("15-dynamic-source.png")

        ee = ees["DO374 custom user execution environment"]
        assert ee["image"] == "hub.lab.example.com/ee-user-supported:2.2" and ee["pull"] == "missing", ee
        assert ee["organization"] == default_org["id"] and ee["credential"] == credentials["Default Execution Environment Registry Credential"]["id"], ee
        result["execution_environment"] = {"image": ee["image"], "pull": ee["pull"], "credential": "Default Execution Environment Registry Credential"}
        go("/#/execution_environments")
        snap("16-execution-environment.png")

        expected = {
            "DO374 static copy project template": (static, projects["DO374 copy file project"], "master_playbook.yml", None, ["/etc/motd.d", "todays_message", "The sun goes down, and then the moon comes  up"]),
            "DO374 dynamic copy project template": (dynamic, projects["DO374 copy file project"], "master_playbook.yml", None, ["/etc/issue.d", "todays_issue", "After the moon goes down, the sun comes up"]),
            "DO374 user project template": (static, projects["DO374 user project"], "main.yml", ee, []),
        }
        for name, (inventory, project, playbook, execution_environment, fragments) in expected.items():
            item = templates[name]
            assert item["inventory"] == inventory["id"] and item["project"] == project["id"], item
            assert item["playbook"] == playbook and item["job_type"] == "run", item
            assert item.get("execution_environment") == (execution_environment["id"] if execution_environment else None), item
            for fragment in fragments:
                assert fragment in item.get("extra_vars", ""), (name, fragment)
            attached = api(f"/api/v2/job_templates/{item['id']}/credentials/?page_size=200")["results"]
            assert credentials["host credential"]["id"] in [credential["id"] for credential in attached], name
            result["templates"].append({"name": name, "id": item["id"], "verified": True})
        go("/#/templates")
        snap("17-templates.png")

        if launch:
            for name in expected:
                template_id = templates[name]["id"]
                go(f"/#/templates/job_template/{template_id}/details")
                button = page.get_by_role("button", name="Launch", exact=True).first
                button.wait_for(state="visible", timeout=120000)
                button.click()
                page.wait_for_url(re.compile(r"/#/jobs/\d+/(output|details)"), timeout=120000)
                job_url = page.url
                job_id = int(re.search(r"/jobs/(\d+)/", job_url).group(1))
                deadline = time.monotonic() + 360
                while time.monotonic() < deadline:
                    status = api(f"/api/v2/jobs/{job_id}/")["status"]
                    if status == "successful":
                        break
                    if status in {"failed", "error", "canceled"}:
                        raise AssertionError(f"{name} job {job_id} status={status}")
                    page.wait_for_timeout(3000)
                else:
                    raise TimeoutError(f"{name} job {job_id} did not finish")
                go(f"/#/jobs/{job_id}/output")
                page.get_by_text("Successful", exact=True).first.wait_for(state="visible", timeout=120000)
                snap(f"17-job-{job_id}.png")
                result["jobs"].append({"template": name, "id": job_id, "url": job_url, "status": "Successful"})
                print(f"JOB_SUCCESS id={job_id} template={name}")

        result["verified"] = True
        result["launched"] = launch
        REPORT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        print(json.dumps(result, ensure_ascii=False, indent=2))
        context.close()
        browser.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--launch", action="store_true")
    args = parser.parse_args()
    main(args.launch)
