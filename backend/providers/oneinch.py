import requests
import time
from typing import List
from .base import BaseProvider
from ..engine.config import ONEINCH_URL, ONEINCH_API_KEY

class OneinchProvider(BaseProvider):
    def __init__(self):
        super().__init__(api_key=ONEINCH_API_KEY)

    @property
    def name(self) -> str:
        return "1inch"

    @property
    def supported_chains(self) -> List[str]:
        return ["1", "10", "56", "100", "137", "42161", "999",  "8453", "43114"]  # Ethereum, BNB, Polygon, Arbitrum, HyperEVM, Base, Avalanche
    
    def get_quote(self, chain: str, from_token: str, to_token: str, from_amount: int, user_address: str = None):
        url = f"{ONEINCH_URL}/{chain}/quote"
        headers = {
            "accept": "*/*",
            "content-type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }
        params = {
            "src": from_token,
            "dst": to_token,
            "amount": str(from_amount)
        }

        start_time = time.perf_counter()
        try:
            response = requests.get(url, headers=headers, params=params, timeout=10)
            elapsed_time = time.perf_counter() - start_time
            response.raise_for_status()
            
            return {
                "name": self.name,
                "output_amount": response.json().get("dstAmount"),
                "elapsed_time": elapsed_time,
                "status_code": response.status_code,
                "raw_response": response.json(),
            }
        except requests.RequestException as e:
            elapsed_time = time.perf_counter() - start_time
            return {
                "name": self.name,
                "error": str(e),
                "elapsed_time": elapsed_time,
                "status_code": e.response.status_code if e.response else None,
            } 