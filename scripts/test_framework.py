#!/usr/bin/env python3
import sys
import os

# Windows-compatible path setup
current_script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_script_dir)
src_path = os.path.join(project_root, 'src')

# Add to Python path
if src_path not in sys.path:
    sys.path.insert(0, src_path)

try:
    from morpheus_framework import MorpheusFramework
    print("✓ Successfully imported MorpheusFramework")
except ImportError as e:
    print(f"✗ Import error: {e}")
    sys.exit(1)

def test_framework():
    print("\n" + "="*50)
    print("    MORPHEUS FRAMEWORK TEST - ENHANCED")
    print("="*50)
    
    # Initialize framework with custom config for faster testing
    framework = MorpheusFramework("config/framework_config.json")
    print("✓ Framework initialized")
    
    # Override config for quicker testing (sample every 5 accesses instead of 1000)
    framework.config["sampling_interval"] = 5
    framework.config["history_window"] = 5
    print("✓ Using faster sampling for demonstration")
    
    print("\n--- Generating Memory Access Patterns ---")
    
    # Pattern 1: Sequential (should trigger sequential prefetcher)
    print("\n1. SEQUENTIAL PATTERN (should trigger sequential prefetching):")
    sequential_prefetches = 0
    for i in range(20):
        addr = 0x1000 + i * 64  # Sequential addresses
        prefetches = framework.process_memory_access(addr)
        if prefetches:
            sequential_prefetches += len(prefetches)
            if i < 5:  # Show first few examples
                print(f"   {hex(addr)} -> Prefetch {len(prefetches)} addresses: {[hex(p) for p in prefetches]}")
    
    # Pattern 2: Random (should trigger different strategy)
    print("\n2. RANDOM PATTERN:")
    import random
    random_prefetches = 0
    for i in range(20):
        addr = random.randint(0x2000, 0x5000)
        prefetches = framework.process_memory_access(addr)
        if prefetches:
            random_prefetches += len(prefetches)
            if i < 3:
                print(f"   {hex(addr)} -> Prefetch {len(prefetches)} addresses")
    
    # Pattern 3: Strided pattern
    print("\n3. STRIDED PATTERN:")
    strided_prefetches = 0
    base = 0x3000
    for i in range(10):
        addr = base + i * 128  # Stride of 128 bytes
        prefetches = framework.process_memory_access(addr)
        if prefetches:
            strided_prefetches += len(prefetches)
            if i < 3:
                print(f"   {hex(addr)} -> Prefetch {len(prefetches)} addresses: {[hex(p) for p in prefetches]}")
    
    # Show comprehensive statistics
    stats = framework.get_framework_stats()
    print("\n" + "="*50)
    print("              COMPREHENSIVE RESULTS")
    print("="*50)
    print(f"Total Memory Accesses: {stats['total_accesses']}")
    print(f"Sequential Prefetches Generated: {sequential_prefetches}")
    print(f"Random Prefetches Generated: {random_prefetches}") 
    print(f"Strided Prefetches Generated: {strided_prefetches}")
    print(f"Total Prefetches: {sequential_prefetches + random_prefetches + strided_prefetches}")
    print(f"Phase Changes Detected: {stats['phase_changes']}")
    print(f"Phase History: {stats['phase_history']}")
    
    if (sequential_prefetches + random_prefetches + strided_prefetches) > 0:
        print("\n✅ SUCCESS: Adaptive prefetching is working!")
    else:
        print("\n⚠️  No prefetches generated. This could be because:")
        print("   - Need more memory accesses to detect patterns")
        print("   - Phase detection model needs training data")
        print("   - All accesses are still in the initial sampling phase")
    
    print("\nTest completed!")

if __name__ == "__main__":
    test_framework()
    input("\nPress Enter to exit...")