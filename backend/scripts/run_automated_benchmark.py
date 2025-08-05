import sys
import os

# Adjust the path to include the backend directory
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ..engine.runner import run_benchmark_for_all_chains
from ..database.db import init_db

def main():
    print("Initializing database...")
    init_db()
    print("Database initialized.")
    
    print("\n🚀 Starting multi-chain benchmark...")
    run_id = run_benchmark_for_all_chains()
    print(f"\n✅ All benchmarks completed! Run ID: {run_id}")

if __name__ == "__main__":
    main()