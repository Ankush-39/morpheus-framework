#!/usr/bin/env python3
import subprocess
import json
import re

def run_baseline_experiments():
    results = {}
    
    algorithms = [
        ("BFS", "bfs -g 12 -n 2"),
        ("PageRank", "pr -g 12 -n 2"), 
        ("Betweenness", "bc -g 12 -n 2"),
        ("SSSP", "sssp -g 12 -n 2")
    ]
    
    for algo_name, algo_cmd in algorithms:
        print(f"Running {algo_name}...")
        
        cmd = f"./run-sniper -- ~/gapbs/{algo_cmd}"
        
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, 
                                  cwd="/home/ankush/snipersim", timeout=60)
            
            # Extract metrics
            ipc = extract_metric(result.stdout, "IPC")
            instructions = extract_metric(result.stdout, "instructions")
            cycles = extract_metric(result.stdout, "cycles")
            
            results[algo_name] = {
                'ipc': ipc,
                'instructions': instructions,
                'cycles': cycles,
                'success': True
            }
            print(f"  ✅ IPC: {ipc}, Instructions: {instructions}")
            
        except Exception as e:
            results[algo_name] = {'success': False, 'error': str(e)}
            print(f"  ❌ Failed: {e}")
    
    # Save baseline results
    with open('/mnt/c/Users/ankus/OneDrive/Desktop/Morpheus/morpheus-framework/results/baseline_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print("Baseline experiments completed!")

def extract_metric(output, metric):
    for line in output.split('\n'):
        if metric in line.lower():
            if 'ipc' in metric:
                match = re.search(r'IPC[\s:]+([\d.]+)', line, re.IGNORECASE)
                if match:
                    return float(match.group(1))
            elif 'instructions' in metric:
                match = re.search(r'([\d.]+[MK]?)\s+instructions', line, re.IGNORECASE)
                if match:
                    return match.group(1)
            elif 'cycles' in metric:
                match = re.search(r'([\d.]+[MK]?)\s+cycles', line, re.IGNORECASE)
                if match:
                    return match.group(1)
    return "N/A"

if __name__ == "__main__":
    run_baseline_experiments()