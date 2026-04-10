"""Salesforce connector with OAuth 2.0."""
import time, requests
from typing import Dict, List, Any
from .base import BaseConnector

TOKEN_URL = "https://login.salesforce.com/services/oauth2/token"

class SalesforceConnector(BaseConnector):
    API_VERSION = "v59.0"
    def __init__(self, config):
        super().__init__(config)
        self._instance_url = None

    def get_auth_url(self, state=""):
        params = {"response_type": "code", "client_id": self.config["client_id"],
                  "redirect_uri": self.config["redirect_uri"], "scope": "api refresh_token"}
        return f"https://login.salesforce.com/services/oauth2/authorize?{'&'.join(f'{k}={v}' for k,v in params.items())}"

    def exchange_code(self, code):
        resp = requests.post(TOKEN_URL, data={"grant_type": "authorization_code", "code": code,
            "client_id": self.config["client_id"], "client_secret": self.config["client_secret"],
            "redirect_uri": self.config["redirect_uri"]})
        resp.raise_for_status()
        data = resp.json()
        self._access_token = data["access_token"]
        self._instance_url = data["instance_url"]
        return data

    def authenticate(self):
        rt = self.config.get("refresh_token")
        if not rt: return False
        resp = requests.post(TOKEN_URL, data={"grant_type": "refresh_token", "refresh_token": rt,
            "client_id": self.config["client_id"], "client_secret": self.config["client_secret"]})
        if resp.status_code == 200:
            data = resp.json()
            self._access_token = data["access_token"]
            self._instance_url = data["instance_url"]
            return True
        return False

    def fetch_contacts(self, since=None):
        soql = "SELECT Id, FirstName, LastName, Email FROM Contact"
        if since: soql += f" WHERE LastModifiedDate > {since}"
        resp = requests.get(f"{self._instance_url}/services/data/{self.API_VERSION}/query",
            headers={"Authorization": f"Bearer {self._access_token}"}, params={"q": soql})
        resp.raise_for_status()
        return resp.json().get("records", [])

    def push_contacts(self, contacts): raise NotImplementedError
    def fetch_deals(self, since=None): raise NotImplementedError
