import time
import json

# Import numpy with error handling
try:
    import numpy as np
    NUMPY_AVAILABLE = True
except ImportError:
    print("Warning: numpy not available. Using fallback implementations.")
    NUMPY_AVAILABLE = False
    # Create a simple fallback for random numbers
    import random
    class NumpyFallback:
        def random(self):
            return random.random()
        def randint(self, low, high, size=None):
            if size:
                return [random.randint(low, high-1) for _ in range(size)]
            return random.randint(low, high-1)
    np = NumpyFallback()

from phase_detector import PhaseDetector
from prefetch_policy import PrefetchPolicyEngine

class MorpheusFramework:
    def __init__(self, config_path="config/framework_config.json"):
        self.phase_detector = PhaseDetector()
        self.policy_engine = PrefetchPolicyEngine()
        self.phase_history = []
        self.memory_access_history = []
        self.config = self.load_config(config_path)
        
        # Load pre-trained model if available
        try:
            self.phase_detector.load_model('config/phase_model.pkl')
        except:
            print("No pre-trained model found. Phase detection will not work until model is trained.")
    
    def load_config(self, config_path):
        """Load framework configuration"""
        default_config = {
            "sampling_interval": 1000,  # Sample every 1000 memory accesses
            "history_window": 10,
            "prefetch_degree": 4
        }
        
        try:
            with open(config_path, 'r') as f:
                user_config = json.load(f)
                default_config.update(user_config)
        except FileNotFoundError:
            print(f"Config file {config_path} not found. Using default configuration.")
        
        return default_config
    
    def monitor_hardware_counters(self):
        """Simulate reading hardware performance counters"""
        # In real implementation, this would read actual HPCs
        # For simulation, return mock data based on current behavior
        
        # Use numpy if available, otherwise use fallback
        if NUMPY_AVAILABLE:
            return {
                'instructions': np.random.randint(500, 1500),
                'cycles': np.random.randint(500, 2000),
                'l2_misses': np.random.randint(0, 1000),
                'l2_accesses': 1000,
                'branch_mispredicts': np.random.randint(0, 100),
                'branches': 500
            }
        else:
            # Fallback without numpy
            import random
            return {
                'instructions': random.randint(500, 1500),
                'cycles': random.randint(500, 2000),
                'l2_misses': random.randint(0, 1000),
                'l2_accesses': 1000,
                'branch_mispredicts': random.randint(0, 100),
                'branches': 500
            }
    
    def process_memory_access(self, address, access_type="read"):
        """Process a memory access and determine if prefetching is needed"""
        self.memory_access_history.append(address)
        
        # Sample HPCs at regular intervals
        if len(self.memory_access_history) % self.config["sampling_interval"] == 0:
            hpc_data = self.monitor_hardware_counters()
            current_phase = self.phase_detector.detect_phase(hpc_data)
            self.phase_history.append(current_phase)
            
            print(f"Detected phase: {current_phase}")
            return self.generate_prefetches(address, current_phase)
        
        return []
    
    def generate_prefetches(self, address, phase):
        """Generate prefetch addresses based on current phase"""
        strategy = self.policy_engine.get_prefetch_strategy(phase)
        
        # Use recent history for pattern detection
        recent_history = self.memory_access_history[-self.config["history_window"]:]
        return strategy(address, recent_history)
    
    def get_framework_stats(self):
        """Get framework statistics"""
        return {
            "total_accesses": len(self.memory_access_history),
            "phase_changes": len(set(self.phase_history)),
            "current_phase": self.phase_history[-1] if self.phase_history else "Unknown",
            "phase_history": self.phase_history
        }

# Example usage with simulated memory accesses
if __name__ == "__main__":
    framework = MorpheusFramework()
    
    # Simulate memory access pattern
    if NUMPY_AVAILABLE:
        addresses = list(range(0x1000, 0x2000, 64))  # Sequential
        addresses.extend(np.random.randint(0x2000, 0x10000, 1000))  # Random
        addresses.extend([0x3000, 0x3080, 0x3100, 0x3180])  # Strided
    else:
        # Fallback without numpy
        addresses = list(range(0x1000, 0x2000, 64))  # Sequential
        import random
        addresses.extend([random.randint(0x2000, 0x10000) for _ in range(1000)])  # Random
        addresses.extend([0x3000, 0x3080, 0x3100, 0x3180])  # Strided
    
    prefetch_results = []
    for addr in addresses[:50]:  # Test with first 50 addresses
        prefetches = framework.process_memory_access(addr)
        if prefetches:
            prefetch_results.append((addr, prefetches))
    
    print(f"Generated {len(prefetch_results)} prefetch operations")
    stats = framework.get_framework_stats()
    print(f"Framework stats: {stats}")