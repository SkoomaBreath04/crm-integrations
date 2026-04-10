"""Salesforce connector - IN PROGRESS."""
from .base import BaseConnector

class SalesforceConnector(BaseConnector):
    def authenticate(self): raise NotImplementedError("OAuth flow not yet implemented")
    def fetch_contacts(self, since=None): raise NotImplementedError
    def push_contacts(self, contacts): raise NotImplementedError
    def fetch_deals(self, since=None): raise NotImplementedError
