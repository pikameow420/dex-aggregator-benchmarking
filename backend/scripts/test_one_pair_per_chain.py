import sys
import os
from datetime import datetime

# Adjust the path to include the project root
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from backend.engine.runner import run_benchmark_single_chain
from backend.engine.config import CHAIN_CONFIG
from backend.database.db import init_db, get_db
from backend.database.models import BenchmarkRun

def generate_first_pair_for_chain(chain_id):
    """Generate just the first trading pair for a specific chain."""
    chain_config = CHAIN_CONFIG.get(chain_id)
    if not chain_config or not chain_config.get("trading_tokens"):
        print(f"⚠️ No trading tokens configured for chain {chain_id}, skipping.")
        return None

    normalization_token = chain_config["normalization_token"]
    trading_token = chain_config["trading_tokens"][0]  # Get the first one

    pair_name = f"{trading_token['symbol']}->{normalization_token['symbol']}"
    pair = {
        "name": pair_name,
        "input_token_address": trading_token["address"],
        "output_token_address": normalization_token["address"],
    }
    
    print(f"✅ Generated test pair for chain {chain_id}: {pair_name}")
    return [pair]


def run_test():
    """Run benchmark for a single pair on each chain."""
    print("Initializing database...")
    init_db()
    print("Database initialized.")

    db_session = next(get_db())

    # Create one benchmark run for this test
    run = BenchmarkRun(start_time=datetime.utcnow())
    db_session.add(run)
    db_session.commit()
    print(f"✅ Created benchmark run #{run.id}")

    chains = CHAIN_CONFIG.keys()
    total_chains = len(chains)

    for idx, chain_id in enumerate(chains, 1):
        print(f"\n📊 [{idx}/{total_chains}] Running benchmark for a single pair on chain {chain_id}...")
        
        # Generate only the first pair for the chain
        single_pair = generate_first_pair_for_chain(chain_id)

        if not single_pair:
            continue

        try:
            # Pass the single pair to the benchmark runner
            run_benchmark_single_chain(chain_id, run, db_session, pairs=single_pair)
            print(f"✅ [{idx}/{total_chains}] Completed benchmark for chain {chain_id}")
        except Exception as e:
            print(f"❌ [{idx}/{total_chains}] Error running benchmark for chain {chain_id}: {e}")

    # Update run end time
    run.end_time = datetime.utcnow()
    db_session.commit()
    run_id = run.id
    db_session.close()

    print(f"\n🎉 Single-pair-per-chain benchmark completed! Run ID: {run.id}")


if __name__ == "__main__":
    run_test() 