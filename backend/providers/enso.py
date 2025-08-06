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
        return ["1", "10", "56", "100", "137", "8453", "42161", "43114" ]  # Ethereum, BNB, Polygon, Arbitrum, HyperEVM, Base, Avalanche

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
            
            # Extract raw output amount - try both new and old format
            response_data = response.json()
            raw_output = response_data.get("amountOut")
            format_used = "new format (amountOut)"
            
            # Fallback to old format if new format not found
            if not raw_output and "tx" in response_data and response_data["tx"]:
                tx_data = response_data["tx"]
                if "tokenOut" in tx_data and tx_data["tokenOut"] and "amount" in tx_data["tokenOut"]:
                    raw_output = tx_data["tokenOut"]["amount"]
                    format_used = "old format (tx.tokenOut.amount)"
            
            formatted_output = None
            
            print(f"🔍 Enso RAW OUTPUT ({format_used}): {raw_output}")
            
            if raw_output:
                try:
                    # Import TOKEN_DECIMALS for decimal conversion
                    from ..engine.runner import TOKEN_DECIMALS
                    
                    # Convert raw amount to decimal format
                    output_decimals = TOKEN_DECIMALS.get(to_token.lower())
                    print(f"🔢 Enso: Output token {to_token} has {output_decimals} decimals")
                    
                    if output_decimals is not None:
                        raw_float = float(raw_output)
                        converted_amount = raw_float / (10 ** output_decimals)
                        # Apply 15 bps reduction as per original script
                        final_amount = converted_amount * 0.9985
                        formatted_output = str(final_amount)
                        print(f"🧮 Enso CONVERSION: {raw_float} ÷ 10^{output_decimals} = {converted_amount}")
                        print(f"🎯 Enso 15bps REDUCTION: {converted_amount} × 0.9985 = {final_amount}")
                        print(f"✅ Enso FINAL OUTPUT: {formatted_output}")
                    else:
                        print(f"⚠️ Enso: Token {to_token} not found in TOKEN_DECIMALS, returning raw amount")
                        formatted_output = str(raw_output)
                        print(f"❌ Enso FINAL OUTPUT (raw): {formatted_output}")
                except Exception as e:
                    print(f"⚠️ Enso: Error converting output amount: {e}, returning raw amount")
                    formatted_output = str(raw_output)
                    print(f"❌ Enso FINAL OUTPUT (error): {formatted_output}")
            else:
                print(f"❌ Enso: No raw output found")
            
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