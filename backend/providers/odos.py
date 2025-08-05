import requests
import time
from typing import List
from .base import BaseProvider
from ..engine.config import ODOS_URL, USER_ADDRESS

class OdosProvider(BaseProvider):
    @property
    def name(self) -> str:
        return "Odos"

    @property
    def supported_chains(self) -> List[str]:
        return ["1", "10", "56", "137", "42161", "999",  "8453", "43114" ]  # Ethereum, BNB, Polygon, Arbitrum, HyperEVM, Base, Avalanche

    def get_quote(self, chain: str, from_token: str, to_token: str, from_amount: int, user_address: str = USER_ADDRESS):
        headers = {
            "accept": "*/*",
            "content-type": "application/json"
        }
        body = {
            "chainId": int(chain),
            "compact": True,
            "gasPrice": 20,
            "inputTokens": [
                {
                    "amount": str(from_amount),
                    "tokenAddress": from_token
                }
            ],
            "outputTokens": [
                {
                    "proportion": 1,
                    "tokenAddress": to_token
                }
            ],
            "referralCode": 0,
            "slippageLimitPercent": 0.5,
            "userAddr": user_address
        }

        start_time = time.perf_counter()
        try:
            response = requests.post(ODOS_URL, headers=headers, json=body, timeout=10)
            elapsed_time = time.perf_counter() - start_time
            response.raise_for_status()
            
            output_amounts = response.json().get("outAmounts")
            output_amount = output_amounts[0] if output_amounts else None

            return {
                "name": self.name,
                "output_amount": output_amount,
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