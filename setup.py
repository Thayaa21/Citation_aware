#!/usr/bin/env python3
"""
Setup script for Knowledge Document Creation System
Run this script to check your environment and setup dependencies.
"""

import os
import subprocess
import sys

def check_python_version():
    """Check if Python version is compatible"""
    print("🐍 Checking Python version...")
    version = sys.version_info
    if version.major == 3 and version.minor >= 8:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - Compatible")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} - Requires Python 3.8+")
        return False

def check_python_dependencies():
    """Check if Python dependencies are installed"""
    print("\n📦 Checking Python dependencies...")
    
    required_packages = [
        ('streamlit', 'streamlit'),
        ('pandas', 'pandas'), 
        ('pymupdf', 'pymupdf'),
        ('pdfplumber', 'pdfplumber'),
        ('langchain', 'langchain'),
        ('nltk', 'nltk'),
        ('sentence_transformers', 'sentence-transformers'),
        ('ollama', 'ollama')
    ]
    
    missing_packages = []
    
    for import_name, package_name in required_packages:
        try:
            __import__(import_name)
            print(f"✅ {package_name}")
        except ImportError:
            print(f"❌ {package_name} - Missing")
            missing_packages.append(package_name)
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("📦 Install with: pip install -r requirements.txt")
        return False
    
    return True

def check_ollama():
    """Check Ollama installation and service"""
    print("\n🤖 Checking Ollama...")
    
    # Check if Ollama is installed
    try:
        result = subprocess.run(['ollama', '--version'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print(f"✅ Ollama installed: {result.stdout.strip()}")
        else:
            print("❌ Ollama not properly installed")
            return False
    except (subprocess.TimeoutExpired, FileNotFoundError):
        print("❌ Ollama not found in PATH")
        print("📥 Install from: https://ollama.ai/")
        return False
    
    # Check if Ollama service is running
    try:
        import requests
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            print("✅ Ollama service running")
            
            # Check for required model
            models = response.json().get('models', [])
            model_names = [model['name'] for model in models]
            required_model = 'llama3.1:8b'
            
            if any(required_model in name for name in model_names):
                print(f"✅ Model {required_model} available")
                return True
            else:
                print(f"⚠️  Model {required_model} not found")
                print("📥 Pull model with: ollama pull llama3.1:8b")
                return False
        else:
            print("❌ Ollama service not responding")
            return False
    except Exception as e:
        print(f"❌ Cannot connect to Ollama: {e}")
        print("🚀 Start Ollama with: ollama serve")
        return False

def setup_nltk_data():
    """Download required NLTK data"""
    print("\n📚 Setting up NLTK data...")
    
    try:
        import nltk
        import ssl
        
        # Workaround for SSL certificate issues
        try:
            _create_unverified_https_context = ssl._create_unverified_context
        except AttributeError:
            pass
        else:
            ssl._create_default_https_context = _create_unverified_https_context
        
        required_data = ['punkt_tab', 'punkt', 'averaged_perceptron_tagger', 'stopwords']
        
        for data in required_data:
            try:
                nltk.download(data, quiet=True)
                print(f"✅ {data}")
            except Exception as e:
                print(f"⚠️  {data}: {e}")
        
        # Test NLTK functionality
        from nltk.tokenize import sent_tokenize
        test_sentences = sent_tokenize("This is a test. This is another test.")
        print("✅ NLTK tokenization working")
        return True
        
    except Exception as e:
        print(f"❌ NLTK setup failed: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 Knowledge Document Creation System - Setup")
    print("=" * 60)
    
    # Check Python version
    python_ok = check_python_version()
    
    # Check dependencies
    deps_ok = check_python_dependencies()
    
    # Check Ollama
    ollama_ok = check_ollama()
    
    # Setup NLTK
    nltk_ok = setup_nltk_data()
    
    print("\n" + "=" * 60)
    print("📋 Setup Summary:")
    print(f"  Python: {'✅' if python_ok else '❌'}")
    print(f"  Dependencies: {'✅' if deps_ok else '❌'}")
    print(f"  Ollama: {'✅' if ollama_ok else '❌'}")
    print(f"  NLTK: {'✅' if nltk_ok else '❌'}")
    
    if all([python_ok, deps_ok, ollama_ok, nltk_ok]):
        print("\n🎉 Setup complete! Ready to run.")
        print("🚀 Start the app: streamlit run main.py")
    else:
        print("\n⚠️  Setup incomplete. Please fix the issues above.")
        if not deps_ok:
            print("📦 Install dependencies: pip install -r requirements.txt")
        if not ollama_ok:
            print("🤖 Setup Ollama: https://ollama.ai/")

if __name__ == "__main__":
    main()
