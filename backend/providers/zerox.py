import requests
import time
from typing import List
from .base import BaseProvider
from ..engine.config import ZEROX_URL, ZEROX_API_KEY, USER_ADDRESS

class ZeroxProvider(BaseProvider):
    def __init__(self):
        super().__init__(api_key=ZEROX_API_KEY)

    @property
    def name(self) -> str:
        return "0x"

    @property
    def supported_chains(self) -> List[str]:
        return ["1", "10", "56", "137", "42161", "999",  "8453", "43114"  ]  # Ethereum, BNB, Polygon, Arbitrum, HyperEVM, Base, Avalanche

    def get_quote(self, chain: str, from_token: str, to_token: str, from_amount: int, user_address: str = USER_ADDRESS):
        headers = {
            "accept": "*/*",
            "content-type": "application/json",
            "0x-api-key": self.api_key,
            "0x-version": "v2"
        }
        params = {
            "sellToken": from_token,
            "buyToken": to_token,
            "sellAmount": str(from_amount),
            "taker": user_address,
            "chainId": chain
        }

        start_time = time.perf_counter()
        try:
            response = requests.get(ZEROX_URL, headers=headers, params=params, timeout=10)
            elapsed_time = time.perf_counter() - start_time
            response.raise_for_status()
            return {
                "name": self.name,
                "output_amount": response.json().get("buyAmount"),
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