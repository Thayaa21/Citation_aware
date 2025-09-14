#!/usr/bin/env python3
"""
Environment setup script for Knowledge Document Creation
"""

import os
import subprocess
import sys

def set_environment_variables():
    """Set required environment variables"""
    print("Setting up environment variables...")
    
    # Set Ollama configuration
    os.environ['LLM_PROVIDER'] = 'ollama'
    os.environ['OLLAMA_MODEL'] = 'llama3.1:8b'
    
    print("✅ Environment variables set:")
    print(f"  LLM_PROVIDER = {os.environ.get('LLM_PROVIDER')}")
    print(f"  OLLAMA_MODEL = {os.environ.get('OLLAMA_MODEL')}")

def check_ollama_installation():
    """Check if Ollama is installed"""
    try:
        result = subprocess.run(['ollama', '--version'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print(f"✅ Ollama is installed: {result.stdout.strip()}")
            return True
        else:
            print("❌ Ollama is not properly installed")
            return False
    except (subprocess.TimeoutExpired, FileNotFoundError):
        print("❌ Ollama is not installed or not in PATH")
        print("Please install Ollama from: https://ollama.ai/")
        return False

def check_ollama_service():
    """Check if Ollama service is running"""
    try:
        import requests
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            print("✅ Ollama service is running")
            return True
        else:
            print("❌ Ollama service is not responding")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Ollama service")
        print("Start Ollama with: ollama serve")
        return False
    except ImportError:
        print("❌ Requests library not available")
        return False

def pull_required_model():
    """Pull the required Ollama model"""
    model_name = os.environ.get('OLLAMA_MODEL', 'llama3.1:8b')
    print(f"Pulling model: {model_name}")
    
    try:
        result = subprocess.run(['ollama', 'pull', model_name], 
                              capture_output=True, text=True, timeout=300)
        if result.returncode == 0:
            print(f"✅ Model {model_name} pulled successfully")
            return True
        else:
            print(f"❌ Failed to pull model {model_name}")
            print(f"Error: {result.stderr}")
            return False
    except subprocess.TimeoutExpired:
        print("❌ Model pull timed out (this can take a while for large models)")
        return False
    except FileNotFoundError:
        print("❌ Ollama command not found")
        return False

def main():
    """Main setup function"""
    print("🚀 Knowledge Document Creation - Environment Setup")
    print("=" * 60)
    
    # Set environment variables
    set_environment_variables()
    print()
    
    # Check Ollama installation
    ollama_installed = check_ollama_installation()
    print()
    
    if not ollama_installed:
        print("❌ Setup incomplete. Please install Ollama first.")
        sys.exit(1)
    
    # Check Ollama service
    ollama_running = check_ollama_service()
    print()
    
    if not ollama_running:
        print("⚠️  Ollama service is not running.")
        print("Please start it with: ollama serve")
        print("Then run this script again.")
        sys.exit(1)
    
    # Check if model is available
    try:
        import requests
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        models = response.json().get('models', [])
        model_names = [model['name'] for model in models]
        
        required_model = os.environ.get('OLLAMA_MODEL', 'llama3.1:8b')
        model_available = any(required_model in name for name in model_names)
        
        if model_available:
            print(f"✅ Required model {required_model} is available")
        else:
            print(f"⚠️  Required model {required_model} not found")
            pull_model = input("Do you want to pull it now? (y/n): ").lower().strip()
            if pull_model == 'y':
                if pull_required_model():
                    print("✅ Model pulled successfully")
                else:
                    print("❌ Failed to pull model")
                    sys.exit(1)
            else:
                print("❌ Setup incomplete without the required model")
                sys.exit(1)
    except Exception as e:
        print(f"❌ Error checking models: {e}")
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("🎉 Environment setup complete!")
    print("\nNext steps:")
    print("1. Activate your virtual environment: source myenv/bin/activate")
    print("2. Install Python dependencies: pip install -r requirements.txt")
    print("3. Run the application: streamlit run main.py")

if __name__ == "__main__":
    main()
