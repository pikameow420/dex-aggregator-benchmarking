#!/usr/bin/env python3

import sys
import os

# Add the project root to the path
sys.path.append('/home/pikameow420/Desktop/code/benchmark')

from backend.database.db import get_db
from backend.database.models import BenchmarkRun, TradeResult
from sqlalchemy import func

def merge_runs_2_to_10():
    """Merge benchmark runs 2-10 into a single run (run 2)"""
    
    print("🔄 Starting database migration to merge runs 2-10...")
    
    db_session = next(get_db())
    
    try:
        # Step 1: Get information about runs 2-10
        runs_to_merge = db_session.query(BenchmarkRun).filter(
            BenchmarkRun.id >= 2,
            BenchmarkRun.id <= 10
        ).order_by(BenchmarkRun.id).all()
        
        if not runs_to_merge:
            print("❌ No runs found in range 2-10")
            return
        
        master_run = runs_to_merge[0]  # Run 2 will be the master
        runs_to_delete = runs_to_merge[1:]  # Runs 3-10 will be merged into run 2
        
        print(f"📊 Found {len(runs_to_merge)} runs to merge")
        print(f"🎯 Master run: #{master_run.id} (started: {master_run.start_time})")
        print(f"🔗 Merging runs: {[run.id for run in runs_to_delete]}")
        
        # Step 2: Count trades to be moved
        total_trades_to_move = 0
        for run in runs_to_delete:
            trade_count = db_session.query(TradeResult).filter(TradeResult.run_id == run.id).count()
            total_trades_to_move += trade_count
            print(f"   Run #{run.id}: {trade_count} trades")
        
        print(f"\n📦 Total trades to move: {total_trades_to_move}")
        
        # Step 3: Get confirmation
        response = input(f"\n❓ Merge {len(runs_to_delete)} runs into run #{master_run.id}? (yes/no): ")
        if response.lower() not in ['yes', 'y']:
            print("❌ Migration cancelled")
            return
        
        # Step 4: Move all trades from runs 3-10 to run 2
        print(f"\n🚀 Moving trades to run #{master_run.id}...")
        
        moved_count = 0
        for run in runs_to_delete:
            # Update all trades from this run to point to master run
            trades_updated = db_session.query(TradeResult).filter(
                TradeResult.run_id == run.id
            ).update(
                {"run_id": master_run.id},
                synchronize_session=False
            )
            moved_count += trades_updated
            print(f"   ✅ Moved {trades_updated} trades from run #{run.id}")
        
        # Step 5: Update master run's end_time to the latest end_time
        latest_end_time = None
        for run in runs_to_merge:
            if run.end_time:
                if latest_end_time is None or run.end_time > latest_end_time:
                    latest_end_time = run.end_time
        
        if latest_end_time:
            master_run.end_time = latest_end_time
            print(f"   ⏰ Updated end time to: {latest_end_time}")
        
        # Step 6: Delete the empty benchmark runs
        print(f"\n🗑️  Deleting empty runs...")
        for run in runs_to_delete:
            db_session.delete(run)
            print(f"   ✅ Deleted run #{run.id}")
        
        # Step 7: Commit all changes
        db_session.commit()
        
        # Step 8: Verify the results
        print(f"\n🎉 Migration completed successfully!")
        print(f"✅ Moved {moved_count} trades to run #{master_run.id}")
        print(f"✅ Deleted {len(runs_to_delete)} empty runs")
        
        # Show final count
        final_trade_count = db_session.query(TradeResult).filter(TradeResult.run_id == master_run.id).count()
        print(f"📊 Run #{master_run.id} now has {final_trade_count} total trades")
        
        # Show chains in the merged run
        chains = db_session.query(TradeResult.chain).filter(
            TradeResult.run_id == master_run.id
        ).distinct().all()
        chain_list = [chain[0] for chain in chains]
        print(f"🌐 Chains in merged run: {chain_list}")
        
    except Exception as e:
        print(f"❌ Error during migration: {e}")
        db_session.rollback()
        raise
    finally:
        db_session.close()

def preview_merge():
    """Preview what the merge would do without making changes"""
    
    print("👀 Previewing merge operation...")
    
    db_session = next(get_db())
    
    try:
        # Get runs 2-10
        runs = db_session.query(BenchmarkRun).filter(
            BenchmarkRun.id >= 2,
            BenchmarkRun.id <= 10
        ).order_by(BenchmarkRun.id).all()
        
        if not runs:
            print("❌ No runs found in range 2-10")
            return
        
        print(f"\n📋 Found {len(runs)} runs to merge:")
        print(f"{'Run ID':<8} {'Start Time':<20} {'End Time':<20} {'Trades':<8} {'Chains'}")
        print("-" * 80)
        
        total_trades = 0
        all_chains = set()
        
        for run in runs:
            trade_count = db_session.query(TradeResult).filter(TradeResult.run_id == run.id).count()
            chains = db_session.query(TradeResult.chain).filter(
                TradeResult.run_id == run.id
            ).distinct().all()
            chain_list = [chain[0] for chain in chains] if chains else []
            
            total_trades += trade_count
            all_chains.update(chain_list)
            
            start_time = run.start_time.strftime("%Y-%m-%d %H:%M:%S") if run.start_time else "None"
            end_time = run.end_time.strftime("%Y-%m-%d %H:%M:%S") if run.end_time else "None"
            
            print(f"{run.id:<8} {start_time:<20} {end_time:<20} {trade_count:<8} {', '.join(chain_list)}")
        
        print("-" * 80)
        print(f"📊 SUMMARY:")
        print(f"   • Total trades: {total_trades}")
        print(f"   • Total chains: {len(all_chains)} ({', '.join(sorted(all_chains))})")
        print(f"   • Master run: #{runs[0].id}")
        print(f"   • Runs to delete: {[run.id for run in runs[1:]]}")
        
    finally:
        db_session.close()

def main():
    print("🔧 Database Migration Tool - Merge Benchmark Runs")
    print("=" * 50)
    
    while True:
        print("\nOptions:")
        print("1. Preview merge (safe, no changes)")
        print("2. Execute merge (WARNING: modifies database)")
        print("3. Exit")
        
        choice = input("\nSelect option (1-3): ").strip()
        
        if choice == "1":
            preview_merge()
        elif choice == "2":
            merge_runs_2_to_10()
            break
        elif choice == "3":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()