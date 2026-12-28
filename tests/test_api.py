"""API tests. Uses a throwaway database called asset_test.
Needs php, a running MySQL/MariaDB, and: pip install pytest requests pandas scikit-learn
Set DB_USER / DB_PASS if your database login is not root with no password."""
import os, subprocess, time
from pathlib import Path
import pytest, requests

APP = Path(__file__).resolve().parent.parent / "ASSETMANGPRJ"
BASE = "http://127.0.0.1:8099/api/"
ENV = {**os.environ, "DB_NAME": "asset_test", "DB_HOST": os.getenv("DB_HOST", "127.0.0.1")}
PASSWORDS = {"Admin": ("admin@example.com", "admin123"),
             "PMO": ("pmo@example.com", "pmo123"),
             "Technician": ("tech@example.com", "tech123")}

def mysql(sql, db=""):
    cmd = ["mysql", "-h", ENV["DB_HOST"], "-u", ENV.get("DB_USER", "root")]
    if ENV.get("DB_PASS"):
        cmd.append("-p" + ENV["DB_PASS"])
    subprocess.run(cmd + ([db] if db else []), input=sql, text=True, check=True)

@pytest.fixture(scope="session", autouse=True)
def server():
    mysql("DROP DATABASE IF EXISTS asset_test; CREATE DATABASE asset_test;")
    mysql((APP / "asset_mang.sql").read_text(), "asset_test")
    proc = subprocess.Popen(["php", "-S", "127.0.0.1:8099", "-t", str(APP)], env=ENV,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    yield
    proc.terminate()

def login(role):
    s = requests.Session()
    email, password = PASSWORDS[role]
    r = s.post(BASE + "login.php", json={"email": email, "password": password, "role": role})
    assert r.status_code == 200 and "password" not in r.json()["data"]
    return s

@pytest.mark.parametrize("page", ["assets", "projects", "tickets", "risk_analysis", "run_model"])
def test_requires_login(page):
    assert requests.get(BASE + page + ".php").status_code == 401

def test_wrong_password_and_wrong_role():
    for body in ({"email": "admin@example.com", "password": "x", "role": "Admin"},
                 {"email": "admin@example.com", "password": "admin123", "role": "PMO"}):
        assert requests.post(BASE + "login.php", json=body).status_code == 401

def test_only_admin_adds_assets():
    assert login("Technician").post(BASE + "assets.php", json={"name": "Pump"}).status_code == 403
    admin = login("Admin")
    assert admin.post(BASE + "assets.php", json={"name": "Pump", "age": 2}).status_code == 200
    assert any(a["name"] == "Pump" for a in admin.get(BASE + "assets.php").json()["data"])

def test_ticket_flow_updates_project_health():
    pmo, tech = login("PMO"), login("Technician")
    def health():
        return next(p["health"] for p in pmo.get(BASE + "projects.php").json()["data"] if p["id"] == 10)
    pmo.post(BASE + "tickets.php", json={"asset_id": 1, "project_id": 10, "priority": "Critical"})
    assert health() == 60
    ticket = pmo.get(BASE + "tickets.php").json()["data"][0]
    r = tech.put(BASE + "tickets.php", json={"id": ticket["id"], "status": "Resolved", "add_cost": 50})
    assert r.status_code == 200
    assert health() == 100

def test_risk_prediction():
    r = login("PMO").post(BASE + "run_model.php",
                          json={"age": 8, "breakdown_count": 4, "repair_cost": 5000, "downtime_hours": 30})
    assert r.json()["status"] == "success"

def test_logout_ends_session():
    s = login("Admin")
    s.get(BASE + "logout.php", allow_redirects=False)
    assert s.get(BASE + "assets.php").status_code == 401
