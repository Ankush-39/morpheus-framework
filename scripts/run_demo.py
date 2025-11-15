import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from morpheus_framework import MorpheusFramework

def run_demo():
    print("🚀 MORPHEUS FRAMEWORK DEMO")
    print("=" * 40)
    
    framework = MorpheusFramework()
    
    # Simulate different graph algorithm patterns
    patterns = {
        "BFS Traversal": [0x1000, 0x1040, 0x1080, 0x10C0, 0x1100],
        "Random Access": [0x2000, 0x3500, 0x2800, 0x4100, 0x2F00],
        "Strided Pattern": [0x3000, 0x3080, 0x3100, 0x3180, 0x3200]
    }
    
    for algo_name, addresses in patterns.items():
        print(f"\n🔍 {algo_name}")
        print("-" * 20)
        
        for i, addr in enumerate(addresses):
            prefetches = framework.process_memory_access(addr)
            print(f"  Access {i+1}: {hex(addr)}")
            if prefetches:
                print(f"    Prefetched: {[hex(p) for p in prefetches]}")
    
    stats = framework.get_framework_stats()
    print(f"\n📊 Final Results:")
    print(f"  Total Operations: {stats['total_accesses']}")
    print(f"  Adaptive Phase Changes: {stats['phase_changes']}")
    print("✅ Demo completed successfully!")

if __name__ == "__main__":
    run_demo()
    input("Press Enter to exit...")