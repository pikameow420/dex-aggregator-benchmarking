#!/usr/bin/env python3

import sys
import os

# Add the project root to the path
sys.path.append('/home/pikameow420/Desktop/code/benchmark')

try:
    print("🗺️  Provider-Chain Mapping Analysis")
    print("=" * 50)
    
    from backend.providers.gluex import GluexProvider
    from backend.providers.zerox import ZeroxProvider
    from backend.providers.odos import OdosProvider
    from backend.providers.enso import EnsoProvider
    from backend.providers.oneinch import OneinchProvider
    from backend.providers.liqdswap import LiqdswapProvider
    from backend.engine.config import CHAIN_CONFIG
    
    # All available providers
    all_providers = [
        GluexProvider(),
        ZeroxProvider(),
        OdosProvider(),
        EnsoProvider(),
        OneinchProvider(),
        LiqdswapProvider()
    ]
    
    # All available chains
    all_chains = list(CHAIN_CONFIG.keys())
    chain_names = {
        "1": "Ethereum",
        "56": "BNB Chain", 
        "137": "Polygon",
        "42161": "Arbitrum",
        "999": "HyperEVM"
    }
    
    print("📋 Provider Support Matrix:")
    print("-" * 70)
    
    # Header
    print(f"{'Provider':<12} ", end="")
    for chain_id in all_chains:
        chain_name = chain_names.get(chain_id, f"Chain {chain_id}")
        print(f"{chain_name:<12} ", end="")
    print()
    print("-" * 70)
    
    # Provider rows
    for provider in all_providers:
        print(f"{provider.name:<12} ", end="")
        for chain_id in all_chains:
            support = "✅" if provider.supports_chain(chain_id) else "❌"
            print(f"{support:<12} ", end="")
        print(f" Supports: {len(provider.supported_chains)} chains")
    
    print("\n" + "=" * 70)
    print("🔗 Chain-Provider Mapping:")
    print("-" * 70)
    
    for chain_id in all_chains:
        chain_name = chain_names.get(chain_id, f"Chain {chain_id}")
        supporting_providers = [p for p in all_providers if p.supports_chain(chain_id)]
        provider_names = [p.name for p in supporting_providers]
        
        print(f"🌐 {chain_name} ({chain_id}):")
        print(f"   Providers: {', '.join(provider_names)} ({len(provider_names)} total)")
        
        if chain_id in CHAIN_CONFIG:
            config = CHAIN_CONFIG[chain_id]
            print(f"   Normalization: {config['normalization_token']['symbol']}")
            print(f"   Trading tokens: {len(config['trading_tokens'])} tokens")
            pairs_count = len(config['trading_tokens']) * 2  # bidirectional
            print(f"   Trading pairs: ~{pairs_count} pairs")
        print()
    
    print("=" * 70)
    print("📊 Summary:")
    print(f"• Total providers: {len(all_providers)}")
    print(f"• Total chains: {len(all_chains)}")
    
    # Provider with most chain support
    max_support = max(all_providers, key=lambda p: len(p.supported_chains))
    print(f"• Most universal provider: {max_support.name} ({len(max_support.supported_chains)} chains)")
    
    # Chain with most provider support
    chain_support_counts = {}
    for chain_id in all_chains:
        count = len([p for p in all_providers if p.supports_chain(chain_id)])
        chain_support_counts[chain_id] = count
    
    best_supported_chain = max(chain_support_counts.items(), key=lambda x: x[1])
    chain_name = chain_names.get(best_supported_chain[0], f"Chain {best_supported_chain[0]}")
    print(f"• Best supported chain: {chain_name} ({best_supported_chain[1]} providers)")
    
    # Exclusive providers
    exclusive_providers = []
    for provider in all_providers:
        if len(provider.supported_chains) == 1:
            exclusive_providers.append((provider.name, provider.supported_chains[0]))
    
    if exclusive_providers:
        print(f"• Chain-exclusive providers:")
        for name, chain in exclusive_providers:
            chain_name = chain_names.get(chain, f"Chain {chain}")
            print(f"  - {name}: {chain_name} only")
    
    print("\n🎯 This mapping will automatically optimize benchmark runs:")
    print("• HyperEVM (999): Only GlueX + Liqdswap (fast)")
    print("• Other chains: Full provider suite (comprehensive)")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()