import requests
import time
from typing import List
from .base import BaseProvider
from ..engine.config import GLUEX_URL, GLUEX_API_KEY, USER_ADDRESS

class GluexProvider(BaseProvider):
    def __init__(self):
        super().__init__(api_key=GLUEX_API_KEY)

    @property
    def name(self) -> str:
        return "GlueX"

    @property
    def supported_chains(self) -> List[str]:
        return ["1", "10", "56", "100", "137", "42161", "999",  "8453", "43114" ]  # Ethereum, BNB, Polygon, Arbitrum, HyperEVM, Base, Avalanche

    def get_quote(self, chain: str, from_token: str, to_token: str, from_amount: int, user_address: str = USER_ADDRESS):
        headers = {
            "accept": "*/*",
            "content-type": "application/json",
            "origin": "https://dapp.gluex.xyz",
            "user-agent": "python-requests/2.x",
            "x-api-key": self.api_key
        }
        
        body = {
            "userAddress": user_address,
            "outputReceiver": user_address,
            "isPermit2": False,
            "computeStable": True,
            "computeEstimate": True,
            "inputToken": from_token,
            "outputToken": to_token,
            "inputAmount": str(from_amount),
            "networkID": chain,
            "uniquePID": "98b43c33ceb5cefb1e76f23f5b2212de89ce346ad7897023e4369afefa93b1ea"
        }

        start_time = time.perf_counter()
        try:
            response = requests.post(GLUEX_URL, headers=headers, json=body, timeout=10)
            elapsed_time = time.perf_counter() - start_time
            response.raise_for_status()
            
            # Extract raw output amount
            raw_output = response.json().get("result", {}).get("outputAmount")
            formatted_output = None
            
            print(f"🔍 GlueX RAW OUTPUT: {raw_output}")
            
            if raw_output:
                try:
                    # Import TOKEN_DECIMALS for decimal conversion
                    from ..engine.runner import TOKEN_DECIMALS
                    
                    # Convert raw amount to decimal format
                    output_decimals = TOKEN_DECIMALS.get(to_token.lower())
                    print(f"🔢 GlueX: Output token {to_token} has {output_decimals} decimals")
                    
                    if output_decimals is not None:
                        raw_float = float(raw_output)
                        converted_amount = raw_float / (10 ** output_decimals)
                        formatted_output = str(converted_amount)
                        print(f"🧮 GlueX CONVERSION: {raw_float} ÷ 10^{output_decimals} = {converted_amount}")
                        print(f"✅ GlueX FINAL OUTPUT: {formatted_output}")
                    else:
                        print(f"⚠️ GlueX: Token {to_token} not found in TOKEN_DECIMALS, returning raw amount")
                        formatted_output = str(raw_output)
                        print(f"❌ GlueX FINAL OUTPUT (raw): {formatted_output}")
                except Exception as e:
                    print(f"⚠️ GlueX: Error converting output amount: {e}, returning raw amount")
                    formatted_output = str(raw_output)
                    print(f"❌ GlueX FINAL OUTPUT (error): {formatted_output}")
            else:
                print(f"❌ GlueX: No raw output found")
            
            return {
                "name": self.name,
                "output_amount": formatted_output,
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