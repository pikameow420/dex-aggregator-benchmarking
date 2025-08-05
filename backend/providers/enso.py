import requests
import time
from typing import List
from .base import BaseProvider
from ..engine.config import ENSO_URL, USER_ADDRESS

class EnsoProvider(BaseProvider):
    @property
    def name(self) -> str:
        return "Enso"

    @property
    def supported_chains(self) -> List[str]:
        return ["1", "10", "56", "100", "137", "999", "8453", "42161", "43114" ]  # Ethereum, BNB, Polygon, Arbitrum, HyperEVM, Base, Avalanche

    def get_quote(self, chain: str, from_token: str, to_token: str, from_amount: int, user_address: str = USER_ADDRESS):
        headers = {
            "accept": "*/*",
            "content-type": "application/json",
        }
        payload = {
            "chainId": int(chain),
            "fromAddress": user_address,
            "routingStrategy": "router",
            "tokenIn": [from_token],
            "tokenOut": [to_token],
            "toEoa": True,
            "receiver": user_address,
            "spender": user_address,
            "amountIn": [str(from_amount)],
            "slippage": "50",
        }

        start_time = time.perf_counter()
        try:
            response = requests.post(ENSO_URL, headers=headers, json=payload, timeout=20)
            elapsed_time = time.perf_counter() - start_time
            response.raise_for_status()
            
            return {
                "name": self.name,
                "output_amount": response.json().get("amountOut"),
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