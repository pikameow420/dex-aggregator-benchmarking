import sys
import os
from datetime import datetime

# Adjust the path to include the project root
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from backend.engine.runner import run_benchmark_single_chain
from backend.engine.config import CHAIN_CONFIG
from backend.database.db import init_db, get_db
from backend.database.models import BenchmarkRun

# --- Configuration ---
TARGET_CHAIN_ID = "999"  # HyperEVM
NUMBER_OF_PAIRS_TO_TEST = 5
# ---------------------

def generate_test_pairs_for_chain(chain_id, num_pairs):
    """Generate a specified number of test pairs for a chain."""
    chain_config = CHAIN_CONFIG.get(chain_id)
    if not chain_config:
        print(f"❌ No config found for chain {chain_id}")
        return []

    normalization_token = chain_config["normalization_token"]
    trading_tokens = chain_config["trading_tokens"]

    if len(trading_tokens) < num_pairs:
        print(f"⚠️ Not enough trading tokens configured for chain {chain_id} to generate {num_pairs} pairs.")
        # We can still proceed with fewer pairs if desired
        num_pairs = len(trading_tokens)

    pairs = []
    
    # Create pairs: trading_token -> normalization_token
    for i in range(num_pairs):
        token = trading_tokens[i]
        pair_name = f"{token['symbol']}->{normalization_token['symbol']}"
        pairs.append({
            "name": pair_name,
            "input_token_address": token["address"],
            "output_token_address": normalization_token["address"]
        })
        print(f"➡️  Generated pair: {pair_name}")

    print(f"✅ Generated {len(pairs)} test pairs for chain {chain_id}")
    return pairs

def run_test():
    """Run benchmark for five pairs on a single specified chain."""
    print("Initializing database...")
    init_db()
    print("Database initialized.")

    db_session = next(get_db())

    # Create one benchmark run for this test
    run = BenchmarkRun(start_time=datetime.utcnow())
    db_session.add(run)
    db_session.commit()
    print(f"✅ Created benchmark run #{run.id} for chain {TARGET_CHAIN_ID}")

    # Generate the test pairs
    test_pairs = generate_test_pairs_for_chain(TARGET_CHAIN_ID, NUMBER_OF_PAIRS_TO_TEST)

    if not test_pairs:
        print(f"❌ Could not generate pairs for chain {TARGET_CHAIN_ID}. Exiting.")
        db_session.close()
        return

    try:
        # Pass the selected pairs to the benchmark runner
        print(f"\n📊 Running benchmark for {len(test_pairs)} pairs on chain {TARGET_CHAIN_ID}...")
        run_benchmark_single_chain(TARGET_CHAIN_ID, run, db_session, pairs=test_pairs)
        print(f"✅ Completed benchmark for chain {TARGET_CHAIN_ID}")
    except Exception as e:
        print(f"❌ Error running benchmark for chain {TARGET_CHAIN_ID}: {e}")

    # Update run end time
    run.end_time = datetime.utcnow()
    db_session.commit()
    run_id = run.id
    db_session.close()

    print(f"\n🎉 Five-pair test benchmark completed! Run ID: {run.id}")


if __name__ == "__main__":
    run_test()