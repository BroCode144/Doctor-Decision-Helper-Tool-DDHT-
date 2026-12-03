"""Load test (PNFR-08 Response time) with Locust.

Fake patients and doctors log in once, then keep opening the pages real users open most, waiting 1-3 seconds
between clicks like a person would. Run it against a separate copy of the backend with its own database, so the
thousands of test requests don't fill the real audit log:

    locust -f tests/load/locustfile.py --host http://127.0.0.1:8020 --users 50 --spawn-rate 5 --run-time 1m \
           --headless --csv load_50 --html load_50.html

Logins use the demo accounts (fictional seed data) with the right password, so the brute-force lock never triggers.
"""
from locust import HttpUser, between, task


class _SignedIn(HttpUser):
    abstract = True
    wait_time = between(1, 3)
    email = password = ""

    def on_start(self):
        r = self.client.post("/auth/login", json={"email": self.email, "password": self.password}, name="POST /auth/login")
        self.client.headers["Authorization"] = f"Bearer {r.json()['access_token']}"


class Patient(_SignedIn):
    weight = 3  # most users are patients
    email, password = "patient@ddht.demo", "patient123"

    @task(3)
    def home(self):
        self.client.get("/users/me", name="GET /users/me")

    @task(3)
    def records(self):
        self.client.get("/patients/P001/records", name="GET patient records")

    @task(2)
    def timeline(self):
        self.client.get("/patients/P001/timeline", name="GET patient timeline")

    @task(2)
    def documents(self):
        self.client.get("/patients/P001/documents", name="GET patient documents")

    @task(1)
    def appointments(self):
        self.client.get("/appointments?scope=upcoming", name="GET appointments")


class Doctor(_SignedIn):
    weight = 1
    email, password = "doctor@ddht.demo", "doctor123"

    @task(2)
    def search(self):
        self.client.get("/patients?q=Rahul", name="GET patient search")

    @task(3)
    def open_patient(self):
        self.client.get("/patients/P001/records", name="GET patient records")

    @task(2)
    def timeline(self):
        self.client.get("/patients/P001/timeline", name="GET patient timeline")

    @task(1)
    def appointments(self):
        self.client.get("/appointments?scope=upcoming", name="GET appointments")
