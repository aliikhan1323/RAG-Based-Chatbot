"""
Test script to verify the chatbot setup is working correctly.
Run this after installing dependencies to ensure everything is set up properly.
"""

import sys
import os

def test_imports():
    """Test if all required packages can be imported."""
    print("Testing imports...")
    try:
        import sentence_transformers
        print("✓ sentence-transformers imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import sentence-transformers: {e}")
        return False
    
    try:
        import faiss
        print("✓ faiss-cpu imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import faiss-cpu: {e}")
        return False
    
    try:
        import numpy
        print("✓ numpy imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import numpy: {e}")
        return False
    
    try:
        import torch
        print(f"✓ torch imported successfully (version: {torch.__version__})")
    except ImportError as e:
        print(f"✗ Failed to import torch: {e}")
        return False
    
    return True

def test_model_loading():
    """Test if the model can be loaded."""
    print("\nTesting model loading...")
    try:
        from sentence_transformers import SentenceTransformer
        print("Loading model 'all-MiniLM-L6-v2' (this may take a moment on first run)...")
        model = SentenceTransformer('all-MiniLM-L6-v2')
        print("✓ Model loaded successfully")
        return True
    except Exception as e:
        print(f"✗ Failed to load model: {e}")
        return False

def test_faq_data():
    """Test if FAQ data file exists and is valid."""
    print("\nTesting FAQ data...")
    faq_file = 'faq_data.json'
    if not os.path.exists(faq_file):
        print(f"✗ FAQ file not found: {faq_file}")
        return False
    
    try:
        import json
        with open(faq_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        if 'faqs' not in data:
            print("✗ FAQ file missing 'faqs' key")
            return False
        
        if len(data['faqs']) == 0:
            print("✗ FAQ file has no FAQs")
            return False
        
        print(f"✓ FAQ data loaded successfully ({len(data['faqs'])} FAQs found)")
        return True
    except Exception as e:
        print(f"✗ Failed to load FAQ data: {e}")
        return False

def test_chatbot_initialization():
    """Test if the chatbot can be initialized."""
    print("\nTesting chatbot initialization...")
    try:
        from chatbot import LMCChatbot
        print("Initializing chatbot (this may take a moment)...")
        chatbot = LMCChatbot()
        print("✓ Chatbot initialized successfully")
        return True, chatbot
    except Exception as e:
        print(f"✗ Failed to initialize chatbot: {e}")
        import traceback
        traceback.print_exc()
        return False, None

def test_search():
    """Test if similarity search works."""
    print("\nTesting similarity search...")
    try:
        from chatbot import LMCChatbot
        chatbot = LMCChatbot()
        
        test_queries = [
            "What are the visiting hours?",
            "How do I book an appointment?",
            "What departments are available?"
        ]
        
        for query in test_queries:
            results = chatbot.search(query, top_k=1)
            if results:
                print(f"✓ Query: '{query}' -> Found answer")
            else:
                print(f"✗ Query: '{query}' -> No results found")
                return False
        
        return True
    except Exception as e:
        print(f"✗ Search test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Run all tests."""
    print("="*60)
    print("LMC Hospital Chatbot - Setup Verification")
    print("="*60)
    
    all_passed = True
    
    # Test imports
    if not test_imports():
        all_passed = False
        print("\n⚠ Some imports failed. Please install dependencies:")
        print("  pip install -r requirements.txt")
        return
    
    # Test model loading
    if not test_model_loading():
        all_passed = False
        print("\n⚠ Model loading failed. Check your internet connection.")
        return
    
    # Test FAQ data
    if not test_faq_data():
        all_passed = False
        print("\n⚠ FAQ data test failed. Make sure faq_data.json exists.")
        return
    
    # Test chatbot initialization
    chatbot_ok, chatbot = test_chatbot_initialization()
    if not chatbot_ok:
        all_passed = False
        return
    
    # Test search functionality
    if not test_search():
        all_passed = False
        return
    
    # Final result
    print("\n" + "="*60)
    if all_passed:
        print("✓ All tests passed! Your chatbot is ready to use.")
        print("\nRun 'python chatbot.py' to start chatting!")
    else:
        print("✗ Some tests failed. Please check the errors above.")
    print("="*60)

if __name__ == "__main__":
    main()

