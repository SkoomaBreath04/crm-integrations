from abc import ABC, abstractmethod
from typing import Dict, List, Any

class BaseConnector(ABC):
    def __init__(self, config: Dict[str, str]):
        self.config = config
        self._access_token = None

    @abstractmethod
    def authenticate(self) -> bool: pass
    @abstractmethod
    def fetch_contacts(self, since=None) -> List[Dict[str, Any]]: pass
    @abstractmethod
    def push_contacts(self, contacts) -> Dict[str, Any]: pass
    @abstractmethod
    def fetch_deals(self, since=None) -> List[Dict[str, Any]]: pass
