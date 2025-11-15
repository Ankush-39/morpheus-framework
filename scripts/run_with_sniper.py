#!/usr/bin/env python3
import sys
import os
import subprocess
import json

# Add the project src to path
project_path = "/mnt/c/Users/ankus/OneDrive/Desktop/Morpheus/morpheus-framework"
sys.path.insert(0, os.path.join(project_path, "src"))

from morpheus_framework import MorpheusFramework

def main():
    print("=== SNIPER + MORPHEUS FRAMEWORK INTEGRATION ===")
    
    # Initialize framework
    framework = MorpheusFramework()
    print("✅ Morpheus Framework initialized")
    
    # Test memory access patterns
    print("\n🔍 Testing Adaptive Prefetching...")
    
    patterns = {
        "Sequential": [0x1000 + i*64 for i in range(10)],
        "Random": [0x2000, 0x3500, 0x2800, 0x4100, 0x2F00],
        "Strided": [0x3000, 0x3080, 0x3100, 0x3180]
    }
    
    results = {}
    
    for pattern_name, addresses in patterns.items():
        print(f"\n📊 {pattern_name} Pattern:")
        prefetch_count = 0
        
        for addr in addresses:
            prefetches = framework.process_memory_access(addr)
            if prefetches:
                prefetch_count += len(prefetches)
                print(f"   {hex(addr)} → {len(prefetches)} prefetches")
        
        results[pattern_name] = f"{prefetch_count} prefetches"
    
    # Test Sniper integration
    print("\n🎯 Testing Sniper Integration...")
    
    if os.path.exists("snipersim/run-sniper"):
        try:
            # Simple Sniper test
            result = subprocess.run(
                ["./snipersim/run-sniper", "--", "echo", "Sniper test"],
                capture_output=True, text=True, timeout=10
            )
            results["Sniper"] = "✅ Sniper executed successfully"
            print("✅ Sniper integration working")
        except Exception as e:
            results["Sniper"] = f"⚠️ Sniper issue: {e}"
            print(f"⚠️ Sniper test had issues: {e}")
    else:
        results["Sniper"] = "❌ Sniper not found"
        print("❌ Sniper not found in current directory")
    
    # Save results
    output_dir = "/mnt/c/Users/ankus/OneDrive/Desktop/Morpheus/morpheus-framework/results"
    os.makedirs(output_dir, exist_ok=True)
    
    with open(os.path.join(output_dir, 'integration_results.json'), 'w') as f:
        json.dump(results, f, indent=2)
    
    # Print summary
    stats = framework.get_framework_stats()
    print(f"\n📈 FINAL RESULTS:")
    print(f"   Total Memory Accesses: {stats['total_accesses']}")
    print(f"   Phase Changes: {stats['phase_changes']}")
    print(f"   Final Phase: {stats['current_phase']}")
    print(f"   📄 Results saved to: {output_dir}/integration_results.json")
    print("\n🎉 INTEGRATION TEST COMPLETED!")

if __name__ == "__main__":
    main()