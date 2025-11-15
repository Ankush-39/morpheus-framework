import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import StandardScaler
import json
import time

class PhaseDetector:
    def __init__(self, model_path=None):
        self.scaler = StandardScaler()
        self.phase_labels = {
            0: "Dense Sequential",
            1: "Sparse Random", 
            2: "Pointer Chasing"
        }
        
        if model_path:
            self.load_model(model_path)
        else:
            # Initialize with a simple decision tree
            self.model = DecisionTreeClassifier(
                max_depth=5,
                min_samples_split=10,
                min_samples_leaf=5
            )
            self.is_trained = False
    
    def extract_features(self, hpc_data):
        """Extract features from Hardware Performance Counters"""
        features = []
        
        # Normalize and extract key metrics
        ipc = hpc_data.get('instructions', 1) / max(hpc_data.get('cycles', 1), 1)
        l2_miss_rate = hpc_data.get('l2_misses', 0) / max(hpc_data.get('l2_accesses', 1), 1)
        branch_mispred_rate = hpc_data.get('branch_mispredicts', 0) / max(hpc_data.get('branches', 1), 1)
        
        features.extend([ipc, l2_miss_rate, branch_mispred_rate])
        return np.array(features).reshape(1, -1)
    
    def detect_phase(self, hpc_data):
        """Detect current execution phase"""
        if not self.is_trained:
            return "Unknown"
        
        features = self.extract_features(hpc_data)
        features_scaled = self.scaler.transform(features)
        phase_id = self.model.predict(features_scaled)[0]
        return self.phase_labels.get(phase_id, "Unknown")
    
    def train_model(self, training_data, labels):
        """Train the phase detection model"""
        features = [self.extract_features(data)[0] for data in training_data]
        features_array = np.array(features)
        
        # Scale features
        features_scaled = self.scaler.fit_transform(features_array)
        
        # Train model
        self.model.fit(features_scaled, labels)
        self.is_trained = True
        
        print("Phase detection model trained successfully")
    
    def save_model(self, path):
        """Save the trained model"""
        import joblib
        model_data = {
            'model': self.model,
            'scaler': self.scaler,
            'is_trained': self.is_trained
        }
        joblib.dump(model_data, path)
    
    def load_model(self, path):
        """Load a trained model"""
        import joblib
        model_data = joblib.load(path)
        self.model = model_data['model']
        self.scaler = model_data['scaler']
        self.is_trained = model_data['is_trained']

# Example usage
if __name__ == "__main__":
    detector = PhaseDetector()
    
    # Sample training data (in real scenario, collect from benchmarks)
    training_data = [
        {'instructions': 1000, 'cycles': 1000, 'l2_misses': 50, 'l2_accesses': 1000, 'branch_mispredicts': 10, 'branches': 500},
        {'instructions': 800, 'cycles': 1200, 'l2_misses': 400, 'l2_accesses': 1000, 'branch_mispredicts': 50, 'branches': 500},
        {'instructions': 600, 'cycles': 1500, 'l2_misses': 600, 'l2_accesses': 1000, 'branch_mispredicts': 30, 'branches': 500}
    ]
    labels = [0, 1, 2]  # Corresponding phases
    
    detector.train_model(training_data, labels)
    detector.save_model('config/phase_model.pkl')