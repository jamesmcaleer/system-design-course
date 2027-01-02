"""Runs the checks from section 6 of the design doc.

Run it from this folder: python3 checks.py
It starts a separate copy of the system and deletes that copy at the end,
so it never touches your real items.
"""

import json
import subprocess
import sys
import time
import urllib.error
import urllib.request

API = "http://localhost:8001"
COMPOSE = ["docker", "compose", "-p", "lost-and-found-test",
           "-f", "compose.yaml", "-f", "compose.test.yaml"]


# --- Helpers ---

def compose(*command):
    subprocess.run([*COMPOSE, *command], check=True, capture_output=True)


def send(method, path, body=None):
    """Send a request. Return its status code and its data."""
    request = urllib.request.Request(
        API + path,
        method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            return response.status, json.loads(response.read() or "null")
    except urllib.error.HTTPError as error:
        return error.code, json.loads(error.read())


def wait_until_ready():
    for _ in range(60):
        try:
            if send("GET", "/items")[0] == 200:
                return
        except OSError:
            pass  # the API isn't accepting requests yet
        time.sleep(0.5)
    raise RuntimeError("The system didn't start within 30 seconds.")


def create(**properties):
    status, data = send("POST", "/items", properties)
    assert status == 201, f"create returned {status}: {data}"
    return data["id"]


# --- Checks ---

def check_create():
    id = create(name="Water bottle", color="blue")
    status, item = send("GET", f"/items/{id}")
    assert status == 200, f"get returned {status}"
    assert (item["name"], item["color"], item["status"]) == ("Water bottle", "blue", "lost"), item


def check_update():
    id = create(name="Hat", color="blue", brand="Nike")
    send("PATCH", f"/items/{id}", {"color": "red", "brand": "Adidas"})
    _, item = send("GET", f"/items/{id}")
    assert (item["color"], item["brand"]) == ("red", "Adidas"), item


def check_correct_the_student():
    id = create(name="Scarf")
    send("PATCH", f"/items/{id}", {"status": "found", "returned_to": "wrong-student"})
    send("PATCH", f"/items/{id}", {"returned_to": "right-student"})
    _, item = send("GET", f"/items/{id}")
    assert (item["returned_to"], item["status"]) == ("right-student", "found"), item


def check_database_down():
    id = create(name="Umbrella")
    compose("stop", "db")
    try:
        status, data = send("GET", f"/items/{id}")
    finally:
        compose("start", "db")
        wait_until_ready()
    assert (status, data) == (503, {"detail": "The database is down."}), (status, data)


def check_database_container_replaced():
    id = create(name="Jacket", color="green")
    _, before = send("GET", f"/items/{id}")
    compose("rm", "--stop", "--force", "db")  # delete the container
    compose("up", "-d", "db")                 # create a new one
    wait_until_ready()
    status, after = send("GET", f"/items/{id}")
    assert (status, after) == (200, before), f"before: {before}, after: {status} {after}"


CHECKS = [
    check_create,
    check_update,
    check_correct_the_student,
    check_database_down,
    check_database_container_replaced,
]


def main():
    failed = 0
    try:
        print("Starting a test copy...")
        compose("up", "-d", "--build")
        wait_until_ready()
        for check in CHECKS:
            name = check.__name__.removeprefix("check_").replace("_", " ")
            try:
                check()
                print(f"PASS  {name}")
            except AssertionError as error:
                failed += 1
                print(f"FAIL  {name}\n      {error}")
    finally:
        compose("down", "--volumes")  # deletes only the test copy
    print(f"\n{len(CHECKS) - failed} of {len(CHECKS)} passed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
