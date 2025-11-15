import sys
import os
import time
import random

class GraphBenchmarks:
    def __init__(self, framework):
        self.framework = framework
        self.performance_data = {}
    
    def generate_graph(self, nodes=1000, edges_per_node=5):
        """Generate a synthetic graph for testing"""
        graph = {}
        for i in range(nodes):
            # Each node connects to random other nodes
            connections = random.sample(range(nodes), min(edges_per_node, nodes))
            graph[i] = connections
        return graph
    
    def bfs_simulation(self, graph, start_node=0):
        """Simulate BFS algorithm with memory access patterns"""
        print("Running BFS simulation...")
        visited = set()
        queue = [start_node]
        access_count = 0
        
        start_time = time.time()
        
        while queue:
            node = queue.pop(0)
            if node not in visited:
                visited.add(node)
                
                # Simulate memory accesses for graph traversal
                # Access node data
                node_address = node * 64  # Simulate memory address
                self.framework.process_memory_access(node_address)
                access_count += 1
                
                # Access neighbor list
                if node in graph:
                    for neighbor in graph[node]:
                        neighbor_address = neighbor * 64
                        self.framework.process_memory_access(neighbor_address)
                        access_count += 1
                        
                        if neighbor not in visited:
                            queue.append(neighbor)
        
        end_time = time.time()
        return {
            'execution_time': end_time - start_time,
            'nodes_visited': len(visited),
            'memory_accesses': access_count
        }
    
    def pagerank_simulation(self, graph, iterations=10):
        """Simulate PageRank algorithm"""
        print("Running PageRank simulation...")
        num_nodes = len(graph)
        ranks = {node: 1.0 / num_nodes for node in graph}
        access_count = 0
        
        start_time = time.time()
        
        for _ in range(iterations):
            new_ranks = {}
            for node in graph:
                # Access current rank
                rank_address = hash(node) % 10000
                self.framework.process_memory_access(rank_address)
                access_count += 1
                
                # Calculate new rank
                new_rank = 0.15 / num_nodes  # Teleportation
                
                # Find incoming links
                for src_node in graph:
                    if node in graph[src_node]:
                        src_rank_address = hash(src_node) % 10000
                        self.framework.process_memory_access(src_rank_address)
                        access_count += 1
                        
                        # Random walk probability
                        if graph[src_node]:
                            new_rank += 0.85 * ranks[src_node] / len(graph[src_node])
                
                new_ranks[node] = new_rank
            
            ranks = new_ranks
        
        end_time = time.time()
        return {
            'execution_time': end_time - start_time,
            'iterations': iterations,
            'memory_accesses': access_count
        }
    
    def run_all_benchmarks(self):
        """Run all graph algorithms and collect performance data"""
        graph = self.generate_graph(nodes=500, edges_per_node=4)
        
        print("=== RUNNING GRAPH ALGORITHM BENCHMARKS ===")
        
        # Run BFS
        bfs_results = self.bfs_simulation(graph)
        self.performance_data['BFS'] = bfs_results
        
        # Run PageRank
        pr_results = self.pagerank_simulation(graph, iterations=5)
        self.performance_data['PageRank'] = pr_results
        
        # Get framework statistics
        framework_stats = self.framework.get_framework_stats()
        
        return {
            'algorithm_results': self.performance_data,
            'framework_stats': framework_stats
        }