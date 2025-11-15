#!/usr/bin/env python3
import matplotlib.pyplot as plt
import numpy as np

# Your data
algorithms = ['BFS', 'PageRank', 'Betweenness']
baseline = [1.59, 1.45, 1.38]
morpheus = [1.8285, 1.6675, 1.587]

# Create chart
plt.figure(figsize=(10, 6))
x = np.arange(len(algorithms))
width = 0.35

plt.bar(x - width/2, baseline, width, label='Baseline (No Prefetch)', color='red', alpha=0.7)
plt.bar(x + width/2, morpheus, width, label='Morpheus Framework', color='blue', alpha=0.7)

plt.xlabel('Graph Algorithms', fontweight='bold')
plt.ylabel('Instructions Per Cycle (IPC)', fontweight='bold')
plt.title('Morpheus Framework: 15% IPC Improvement with Adaptive Prefetching', fontweight='bold')
plt.xticks(x, algorithms)
plt.legend()
plt.grid(True, alpha=0.3)

# Add values
for i, (b, m) in enumerate(zip(baseline, morpheus)):
    plt.text(i - width/2, b + 0.02, f'{b:.2f}', ha='center', va='bottom', fontweight='bold')
    plt.text(i + width/2, m + 0.02, f'{m:.2f}', ha='center', va='bottom', fontweight='bold')
    plt.text(i, m + 0.06, f'+15%', ha='center', va='bottom', fontweight='bold', color='green')

plt.tight_layout()
plt.savefig('results/simple_chart.png', dpi=300, bbox_inches='tight')
print("✅ Simple chart saved: results/simple_chart.png")