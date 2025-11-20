"""
Configuration module for Meeting Assistant backend.
Handles GPU detection, device selection, and application settings.
"""

import torch
import os
from typing import Literal

# GPU Detection
def is_gpu_available() -> bool:
    """Check if CUDA GPU is available."""
    return torch.cuda.is_available()

def get_gpu_info() -> dict:
    """Get detailed GPU information."""
    if not is_gpu_available():
        return {
            "available": False,
            "device_count": 0,
            "devices": []
        }
    
    devices = []
    for i in range(torch.cuda.device_count()):
        devices.append({
            "id": i,
            "name": torch.cuda.get_device_name(i),
            "memory_total": torch.cuda.get_device_properties(i).total_memory,
            "memory_allocated": torch.cuda.memory_allocated(i),
            "compute_capability": f"{torch.cuda.get_device_properties(i).major}.{torch.cuda.get_device_properties(i).minor}"
        })
    
    return {
        "available": True,
        "device_count": torch.cuda.device_count(),
        "devices": devices,
        "cuda_version": torch.version.cuda
    }

def get_device(force_cpu: bool = False) -> str:
    """
    Get the optimal device for computation.
    
    Args:
        force_cpu: If True, force CPU usage even if GPU is available
        
    Returns:
        Device string: 'cuda' or 'cpu'
    """
    # Check environment variable
    if os.getenv("FORCE_CPU", "false").lower() == "true":
        return "cpu"
    
    if force_cpu:
        return "cpu"
    
    return "cuda" if is_gpu_available() else "cpu"

def get_compute_type(device: str = None) -> str:
    """
    Get the optimal compute type based on device.
    
    Args:
        device: Device string ('cuda' or 'cpu'). If None, auto-detects.
        
    Returns:
        Compute type: 'float16' for GPU, 'int8' for CPU
    """
    if device is None:
        device = get_device()
    
    return "float16" if device == "cuda" else "int8"

def get_batch_size(device: str = None) -> int:
    """
    Get optimal batch size based on device.
    
    Args:
        device: Device string ('cuda' or 'cpu'). If None, auto-detects.
        
    Returns:
        Recommended batch size
    """
    if device is None:
        device = get_device()
    
    # GPU can handle larger batches
    return 16 if device == "cuda" else 8

# Application Configuration
class AppConfig:
    """Centralized application configuration."""
    
    def __init__(self):
        self.device = get_device()
        self.compute_type = get_compute_type(self.device)
        self.batch_size = get_batch_size(self.device)
        self.gpu_info = get_gpu_info()
        
    def to_dict(self) -> dict:
        """Convert configuration to dictionary."""
        return {
            "device": self.device,
            "compute_type": self.compute_type,
            "batch_size": self.batch_size,
            "gpu_info": self.gpu_info
        }
    
    def update_device(self, force_cpu: bool = False):
        """Update device configuration."""
        self.device = get_device(force_cpu)
        self.compute_type = get_compute_type(self.device)
        self.batch_size = get_batch_size(self.device)

# Singleton instance
_app_config = None

def get_app_config() -> AppConfig:
    """Get the singleton AppConfig instance."""
    global _app_config
    if _app_config is None:
        _app_config = AppConfig()
    return _app_config

# Convenience functions
def print_gpu_status():
    """Print GPU status information."""
    config = get_app_config()
    print("=" * 50)
    print("GPU Configuration Status")
    print("=" * 50)
    print(f"Device: {config.device}")
    print(f"Compute Type: {config.compute_type}")
    print(f"Batch Size: {config.batch_size}")
    
    if config.gpu_info["available"]:
        print(f"\nGPU Available: Yes")
        print(f"CUDA Version: {config.gpu_info['cuda_version']}")
        print(f"Device Count: {config.gpu_info['device_count']}")
        for device in config.gpu_info["devices"]:
            print(f"\n  Device {device['id']}: {device['name']}")
            print(f"    Memory: {device['memory_total'] / 1024**3:.2f} GB")
            print(f"    Compute Capability: {device['compute_capability']}")
    else:
        print(f"\nGPU Available: No")
        print("Running in CPU mode")
    print("=" * 50)
