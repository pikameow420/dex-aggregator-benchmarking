# Let's create a simple test script to debug this
import sys
import os

# Add the project root to the path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    print("Testing imports...")
    from backend.engine.config import CHAIN_CONFIG
    print(f"✅ CHAIN_CONFIG imported successfully")
    print(f"Available chains: {list(CHAIN_CONFIG.keys())}")
    
    from backend.database.db import init_db
    print("✅ init_db imported successfully")
    
    from backend.engine.runner import run_benchmark
    print("✅ run_benchmark imported successfully")
    
    print("\nInitializing database...")
    init_db()
    print("✅ Database initialized")
    
    print(f"\nFound {len(CHAIN_CONFIG)} chains to process")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()