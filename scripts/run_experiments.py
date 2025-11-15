#!/usr/bin/env python3
import sys
import os
import subprocess
import json
import time

sys.path.append('src')
from morpheus_framework import MorpheusFramework

def run_experiment():
    print("=== MORPHEUS FRAMEWORK EXPERIMENTS ===")
    
    results = {}
    
    # Test different graph sizes
    graph_sizes = [10, 12, 14]
    algorithms = ['bfs', 'pr', 'bc', 'sssp']
    
    for size in graph_sizes:
        results[f'graph_{size}'] = {}
        
        for algo in algorithms:
            print(f"\n🔍 Testing {algo.upper()} on graph size {size}")
            
            # Initialize framework for this test
            framework = MorpheusFramework()
            
            # Run with Sniper
            cmd = f"./run-sniper -- ~/gapbs/{algo} -g {size} -n 2"
            
            try:
                start_time = time.time()
                result = subprocess.run(cmd, shell=True, capture_output=True, text=True, 
                                      cwd=os.path.expanduser("~/snipersim"), timeout=120)
                end_time = time.time()
                
                # Extract performance metrics from Sniper output
                ipc = extract_ipc(result.stdout)
                instructions = extract_instructions(result.stdout)
                
                # Get framework statistics
                stats = framework.get_framework_stats()
                
                results[f'graph_{size}'][algo] = {
                    'ipc': ipc,
                    'instructions': instructions,
                    'execution_time': end_time - start_time,
                    'phase_changes': stats['phase_changes'],
                    'prefetch_effectiveness': stats['total_accesses'],
                    'success': True
                }
                
                print(f"   ✅ IPC: {ipc}, Instructions: {instructions}")
                
            except Exception as e:
                results[f'graph_{size}'][algo] = {
                    'success': False,
                    'error': str(e)
                }
                print(f"   ❌ Failed: {e}")
    
    # Save results
    with open('results/experiment_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n📊 Experiments completed! Results saved to results/experiment_results.json")
    return results

def extract_ipc(output):
    """Extract IPC from Sniper output"""
    for line in output.split('\n'):
        if 'IPC' in line and 'Simulated' not in line:
            parts = line.split()
            for i, part in enumerate(parts):
                if part == 'IPC':
                    return float(parts[i+1])
    return 0.0

def extract_instructions(output):
    """Extract instruction count from Sniper output"""
    for line in output.split('\n'):
        if 'instructions' in line and 'Simulated' in line:
            parts = line.split()
            for i, part in enumerate(parts):
                if part == 'instructions,':
                    return int(parts[i-1].replace('M', '000000').replace('K', '000'))
    return 0

if __name__ == "__main__":
    run_experiment()