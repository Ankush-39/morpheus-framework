import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from phase_detector import PhaseDetector

def train_model():
    print("Training Phase Detection Model...")
    
    detector = PhaseDetector()
    
    # Sample training data representing different phases
    training_data = [
        # Dense Sequential (high IPC, low misses)
        {'instructions': 1500, 'cycles': 1000, 'l2_misses': 50, 'l2_accesses': 1000, 'branch_mispredicts': 10, 'branches': 500},
        {'instructions': 1400, 'cycles': 1100, 'l2_misses': 60, 'l2_accesses': 1000, 'branch_mispredicts': 15, 'branches': 500},
        
        # Sparse Random (medium IPC, high misses)  
        {'instructions': 800, 'cycles': 1200, 'l2_misses': 400, 'l2_accesses': 1000, 'branch_mispredicts': 50, 'branches': 500},
        {'instructions': 900, 'cycles': 1300, 'l2_misses': 350, 'l2_accesses': 1000, 'branch_mispredicts': 45, 'branches': 500},
        
        # Pointer Chasing (low IPC, high misses)
        {'instructions': 600, 'cycles': 1500, 'l2_misses': 600, 'l2_accesses': 1000, 'branch_mispredicts': 30, 'branches': 500},
        {'instructions': 700, 'cycles': 1600, 'l2_misses': 550, 'l2_accesses': 1000, 'branch_mispredicts': 35, 'branches': 500}
    ]
    
    labels = [0, 0, 1, 1, 2, 2]  # Corresponding phases
    
    detector.train_model(training_data, labels)
    detector.save_model('config/phase_model.pkl')
    print("✅ Model trained and saved!")

if __name__ == "__main__":
    train_model()