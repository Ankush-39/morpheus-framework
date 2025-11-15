class PrefetchPolicyEngine:
    def __init__(self):
        self.policies = {
            "Dense Sequential": self.sequential_policy,
            "Sparse Random": self.strided_policy,
            "Pointer Chasing": self.ima_policy
        }
        self.current_policy = None
    
    def get_prefetch_strategy(self, phase):
        """Get prefetch strategy for detected phase"""
        self.current_policy = phase
        return self.policies.get(phase, self.default_policy)
    
    def sequential_policy(self, address, history):
        """Sequential prefetching policy"""
        prefetch_addresses = []
        # Prefetch next 4 cache lines
        for i in range(1, 5):
            prefetch_addresses.append(address + i * 64)  # 64-byte cache line
        return prefetch_addresses
    
    def strided_policy(self, address, history):
        """Strided prefetching policy"""
        prefetch_addresses = []
        if len(history) >= 2:
            # Calculate stride
            stride = address - history[-2]
            # Prefetch with detected stride
            for i in range(1, 4):
                prefetch_addresses.append(address + i * stride)
        return prefetch_addresses if prefetch_addresses else self.sequential_policy(address, history)
    
    def ima_policy(self, address, history):
        """Indirect Memory Access prefetching policy"""
        prefetch_addresses = []
        # For pointer chasing, prefetch multiple levels ahead
        # This is a simplified version - in practice would need memory content access
        base_addr = address & ~0x3F  # Align to cache line
        for offset in [0, 64, 128]:  # Prefetch multiple cache lines
            prefetch_addresses.append(base_addr + offset)
        return prefetch_addresses
    
    def default_policy(self, address, history):
        """Default policy - no prefetching"""
        return []

# Example usage
if __name__ == "__main__":
    engine = PrefetchPolicyEngine()
    
    # Test different policies
    test_address = 0x1000
    history = [0x900, 0x980, 0x1000]
    
    for phase in ["Dense Sequential", "Sparse Random", "Pointer Chasing"]:
        strategy = engine.get_prefetch_strategy(phase)
        prefetches = strategy(test_address, history)
        print(f"{phase}: Prefetch addresses {[hex(addr) for addr in prefetches]}")