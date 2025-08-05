import concurrent.futures
import requests
import time
from datetime import datetime
from ..database.db import get_db
from ..database.models import BenchmarkRun, TradeResult, ProviderResult
from .config import CHAIN_CONFIG, TEST_AMOUNTS, EXCHANGE_RATES_URL
from ..providers.gluex import GluexProvider
from ..providers.zerox import ZeroxProvider
from ..providers.odos import OdosProvider
from ..providers.enso import EnsoProvider
from ..providers.oneinch import OneinchProvider
from ..providers.liqdswap import LiqdswapProvider

# Build token decimals mapping for quick lookup
TOKEN_DECIMALS = {}
for chain_config in CHAIN_CONFIG.values():
    # Add normalization token
    norm_token = chain_config["normalization_token"]
    TOKEN_DECIMALS[norm_token["address"]] = norm_token["decimals"]
    # Add trading tokens
    for token in chain_config["trading_tokens"]:
        TOKEN_DECIMALS[token["address"]] = token["decimals"]

def get_token_price_in_usdc(chain_id, token_address):
    """Get token price in USDC using exchange rates API"""
    url = f"{EXCHANGE_RATES_URL}rates/{chain_id}/{token_address}"
    start_time = time.time()
    
    try:
        response = requests.get(url, timeout=10)
        elapsed_time = time.time() - start_time
        
        if response.status_code == 200:
            data = response.json()
            if "data" in data and data["data"]:
                price = float(data["data"]["price"])
                return price, elapsed_time
        
        print(f"Failed to get price for {token_address}: {response.status_code}")
        return None, elapsed_time
        
    except Exception as e:
        elapsed_time = time.time() - start_time
        print(f"Error getting price for {token_address}: {e}")
        return None, elapsed_time

def calculate_input_amount(usd_amount, token_price, decimals):
    """Calculate the input token amount based on USD value and token price"""
    try:
        # token_amount = usd_amount / token_price
        token_amount = usd_amount / token_price
        # Convert to proper decimals (multiply by 10^decimals)
        token_amount_with_decimals = int(token_amount * (10 ** decimals))
        return str(token_amount_with_decimals)
    except Exception as e:
        print(f"Error calculating input amount: {e}")
        return None

def format_output_amount(raw_amount, token_address):
    """Format output amount by dividing by token decimals"""
    try:
        if not raw_amount:
            return None
        
        decimals = TOKEN_DECIMALS.get(token_address, 18)  # Default to 18 if not found
        # Convert from wei-like format to decimal format
        formatted_amount = float(raw_amount) / (10 ** decimals)
        return str(formatted_amount)
    except Exception as e:
        print(f"Error formatting output amount: {e}")
        return None

def generate_pairs_for_chain(chain_id):
    """Generate trading pairs for a specific chain"""
    chain_config = CHAIN_CONFIG.get(chain_id)
    if not chain_config:
        return []
    
    normalization_token = chain_config["normalization_token"]
    trading_tokens = chain_config["trading_tokens"]
    
    pairs = []
    
    # Create pairs: trading_token -> normalization_token
    for token in trading_tokens:
        pair_name = f"{token['symbol']}/{normalization_token['symbol']}"
        pairs.append({
            "name": pair_name,
            "in": token["address"],
            "out": normalization_token["address"]
        })
    
    # Create pairs: normalization_token -> trading_token  
    for token in trading_tokens:
        pair_name = f"{normalization_token['symbol']}/{token['symbol']}"
        pairs.append({
            "name": pair_name,
            "in": normalization_token["address"],
            "out": token["address"]
        })
    
    return pairs

def get_all_token_pairs(chain_id):
    """Get all token pairs for a chain"""
    try:
        pairs = generate_pairs_for_chain(chain_id)
        
        if not pairs:
            print(f"No pairs generated for chain {chain_id}")
            return []
            
        print(f"Generated {len(pairs)} pairs for chain {chain_id}")
        return pairs
        
    except Exception as e:
        print(f"Error generating pairs for chain {chain_id}: {e}")
        return []

def run_benchmark_for_all_chains():
    """Run benchmark for all chains in a single benchmark run"""
    print("🚀 Starting multi-chain benchmark run...")
    
    db_session = next(get_db())
    
    # Create ONE run for all chains
    run = BenchmarkRun(start_time=datetime.utcnow())
    db_session.add(run)
    db_session.commit()
    
    print(f"✅ Created benchmark run #{run.id}")
    
    chains = CHAIN_CONFIG.keys()
    total_chains = len(chains)
    
    for idx, chain_id in enumerate(chains, 1):
        print(f"\n📊 [{idx}/{total_chains}] Running benchmark for chain {chain_id}...")
        try:
            run_benchmark_single_chain(chain_id, run, db_session)
            print(f"✅ [{idx}/{total_chains}] Completed benchmark for chain {chain_id}")
        except Exception as e:
            print(f"❌ [{idx}/{total_chains}] Error in chain {chain_id}: {e}")
    
    # Update run end time
    run.end_time = datetime.utcnow()
    db_session.commit()
    db_session.close()
    
    print(f"\n🎉 Multi-chain benchmark run #{run.id} completed!")
    return run.id

def run_benchmark_single_chain(chain_id: str, benchmark_run, db_session):
    """Run benchmark for a single chain using an existing benchmark run"""
    
    # All available providers
    all_providers = [
        GluexProvider(),
        ZeroxProvider(),
        OdosProvider(),
        EnsoProvider(),
        OneinchProvider(),
        LiqdswapProvider()
    ]
    
    # Filter providers based on chain support
    providers = [provider for provider in all_providers if provider.supports_chain(chain_id)]
    
    if not providers:
        print(f"⚠️  No providers support chain {chain_id}")
        return
    
    provider_names = [provider.name for provider in providers]
    print(f"🔗 Chain {chain_id}: Using providers: {', '.join(provider_names)}")

    token_pairs = get_all_token_pairs(chain_id)

    for pair in token_pairs:
        print(f"\nProcessing pair {pair['name']} on {chain_id}")

        # Get input token price in USDC
        input_token_price, input_time = get_token_price_in_usdc(chain_id, pair["in"])
        if not input_token_price:
            print(f"Failed to get price for {pair['in']} in USDC")
            continue
        
        # Get output token price in USDC (for calculating USD differences)
        output_token_price, output_time = get_token_price_in_usdc(chain_id, pair["out"])
        if not output_token_price:
            print(f"Failed to get price for {pair['out']} in USDC")
            continue

        exchange_rates_time = input_time + output_time

        for amount in TEST_AMOUNTS:
            print(f"  Testing ${amount['usd']} trade...")

            # Calculate proper input amount based on USD amount and token decimals
            input_decimals = TOKEN_DECIMALS.get(pair["in"], 18)
            token_amount = calculate_input_amount(amount["usd"], input_token_price, input_decimals)
            if not token_amount:
                continue

            trade_result = TradeResult(
                run_id=benchmark_run.id,  # Use the shared run ID
                chain=chain_id,
                pair=pair["name"],
                from_token=pair["in"],
                to_token=pair["out"],
                amount_usd=amount["usd"],
                input_amount=str(token_amount)
            )
            db_session.add(trade_result)
            db_session.commit()

            # Make concurrent requests to all providers
            with concurrent.futures.ThreadPoolExecutor(max_workers=len(providers)) as executor:
                futures = {
                    executor.submit(p.get_quote, chain_id, pair["in"], pair["out"], token_amount): p 
                    for p in providers
                }
                
                results = {}
                for future in concurrent.futures.as_completed(futures):
                    provider = futures[future]
                    try:
                        result = future.result()
                        results[provider.name] = result
                        
                        # Format output amount properly by dividing by output token decimals
                        formatted_output = None
                        if result.get("output_amount"):
                            formatted_output = format_output_amount(result["output_amount"], pair["out"])
                        
                        # Store in database with formatted output
                        provider_result = ProviderResult(
                            trade_id=trade_result.id,
                            provider=provider.name,
                            output_amount=formatted_output,  
                            elapsed_time=result.get("elapsed_time"),
                            status_code=result.get("status_code"),
                            error=result.get("error"),
                            raw_response=result.get("raw_response")
                        )
                        db_session.add(provider_result)
                    except Exception as e:
                        print(f"Error processing result for {provider.name}: {e}")

            db_session.commit()

            # Calculate winner and output differences using formatted amounts
            valid_outputs = {}
            for provider_name, result in results.items():
                if result.get("output_amount") and result.get("status_code") == 200:
                    formatted_amount = format_output_amount(result["output_amount"], pair["out"])
                    if formatted_amount:
                        valid_outputs[provider_name] = float(formatted_amount)

            # Determine winner and calculate differences
            winner = "All Error"
            output_diff = None
            output_diff_usd = None

            if len(valid_outputs) > 1:
                # Find winner (highest output)
                winner = max(valid_outputs.items(), key=lambda x: x[1])[0]
                # Calculate difference between best and second best
                sorted_outputs = sorted(valid_outputs.values(), reverse=True)
                output_diff = sorted_outputs[0] - sorted_outputs[1]
                output_diff_usd = output_diff * output_token_price
            elif len(valid_outputs) == 1:
                winner = list(valid_outputs.keys())[0]

            # Store additional calculated data (we could extend the model to include these)
            print(f"Winner: {winner}, Output diff: {output_diff}, USD diff: {output_diff_usd}")

def run_benchmark(chain_id: str):
    """Legacy function - Run benchmark for a single chain (creates its own run)
    
    ⚠️  DEPRECATED: Use run_benchmark_for_all_chains() for proper multi-chain benchmarks
    """
    print("⚠️  WARNING: Using deprecated single-chain benchmark. Consider using run_benchmark_for_all_chains()")
    
    db_session = next(get_db())
    
    run = BenchmarkRun(start_time=datetime.utcnow())
    db_session.add(run)
    db_session.commit()

    run_benchmark_single_chain(chain_id, run, db_session)

    run.end_time = datetime.utcnow()
    db_session.commit()
    db_session.close()
    
    print(f"Benchmark completed for chain {chain_id}")