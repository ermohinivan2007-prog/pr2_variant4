"""Клиент для HTTP API. Имена методов соответствуют Таблице 4."""
import requests

BASE_URL = "http://127.0.0.1:8080"
AUTH = ("admin", "secret")
TIMEOUT = 2

PATH_SUBMIT_MEMBER = "/public/api/submit-member/"
PATH_LOAD_MEMBER = "/public/api/load-member"
PATH_MODIFY_MEMBER = "/public/api/modify-member/"
PATH_SUBMIT_ASSIGNMENT = "/public/api/submit-assignment/"
PATH_LOAD_ASSIGNMENT = "/public/api/load-assignment/"
PATH_MODIFY_ASSIGNMENT = "/public/api/modify-assignment/"
PATH_LOAD_OUTPUT = "/public/api/load-output/"
PATH_LOAD_REPORT = "/public/api/load-report"


class APIClient:
    """Класс-клиент для взаимодействия с HTTP API."""

    def __init__(self, base_url: str = BASE_URL, auth: tuple = AUTH):
        """Инициализация клиента."""
        self.base_url = base_url
        self.auth = auth
        self.session = requests.Session()
        self.session.auth = self.auth

    def member_submit(self, uid: int, data: dict) -> requests.Response:
        """PUT /public/api/submit-member/<uid>"""
        url = f"{self.base_url}{PATH_SUBMIT_MEMBER}{uid}"
        return self.session.put(url, json=data, timeout=TIMEOUT)

    def member_load(self) -> requests.Response:
        """POST /public/api/load-member"""
        url = f"{self.base_url}{PATH_LOAD_MEMBER}"
        return self.session.post(url, timeout=TIMEOUT)

    def member_modify(self, uid: int, data: dict) -> requests.Response:
        """PATCH /public/api/modify-member/<uid>"""
        url = f"{self.base_url}{PATH_MODIFY_MEMBER}{uid}"
        return self.session.patch(url, json=data, timeout=TIMEOUT)

    def assignment_submit(self, uid: int, data: dict) -> requests.Response:
        """PUT /public/api/submit-assignment/<uid>"""
        url = f"{self.base_url}{PATH_SUBMIT_ASSIGNMENT}{uid}"
        return self.session.put(url, json=data, timeout=TIMEOUT)

    def assignment_load(self, member_id: int) -> requests.Response:
        """POST /public/api/load-assignment/<member_id>"""
        url = f"{self.base_url}{PATH_LOAD_ASSIGNMENT}{member_id}"
        return self.session.post(url, timeout=TIMEOUT)

    def assignment_modify(self, uid: int, data: dict) -> requests.Response:
        """PATCH /public/api/modify-assignment/<uid>"""
        url = f"{self.base_url}{PATH_MODIFY_ASSIGNMENT}{uid}"
        return self.session.patch(url, json=data, timeout=TIMEOUT)

    def output_load(self, assignment_id: int) -> requests.Response:
        """POST /public/api/load-output/<assignment_id>"""
        url = f"{self.base_url}{PATH_LOAD_OUTPUT}{assignment_id}"
        return self.session.post(url, timeout=TIMEOUT)

    def report_load(self) -> requests.Response:
        """POST /public/api/load-report"""
        url = f"{self.base_url}{PATH_LOAD_REPORT}"
        return self.session.post(url, timeout=TIMEOUT)