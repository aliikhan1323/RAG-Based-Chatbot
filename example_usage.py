"""
Example script showing how to use the LMC Chatbot programmatically.
This demonstrates how to integrate the chatbot into other applications.
"""

from chatbot import LMCChatbot

def example_basic_usage():
    """Basic example: Get a single answer."""
    print("="*60)
    print("Example 1: Basic Usage - Get Single Answer")
    print("="*60)
    
    # Initialize chatbot
    chatbot = LMCChatbot()
    
    # Ask a question
    query = "What are the visiting hours?"
    answer = chatbot.get_answer(query)
    
    print(f"\nQuery: {query}")
    print(f"Answer: {answer}\n")

def example_multiple_results():
    """Example: Get multiple relevant results."""
    print("="*60)
    print("Example 2: Get Multiple Relevant Results")
    print("="*60)
    
    chatbot = LMCChatbot()
    
    query = "appointment booking"
    results = chatbot.search(query, top_k=3)
    
    print(f"\nQuery: {query}")
    print(f"\nTop {len(results)} relevant results:\n")
    
    for i, result in enumerate(results, 1):
        print(f"{i}. Question: {result['question']}")
        print(f"   Answer: {result['answer']}")
        print(f"   Similarity Score: {result['score']:.4f}")
        print()

def example_batch_queries():
    """Example: Process multiple queries at once."""
    print("="*60)
    print("Example 3: Batch Processing Multiple Queries")
    print("="*60)
    
    chatbot = LMCChatbot()
    
    queries = [
        "What are the visiting hours?",
        "How can I book an appointment?",
        "What departments are available?",
        "Do you have emergency services?",
        "What is the hospital address?"
    ]
    
    print("\nProcessing multiple queries:\n")
    for query in queries:
        answer = chatbot.get_answer(query)
        print(f"Q: {query}")
        print(f"A: {answer}\n")

def example_with_threshold():
    """Example: Only return answers above a confidence threshold."""
    print("="*60)
    print("Example 4: Using Confidence Threshold")
    print("="*60)
    
    chatbot = LMCChatbot()
    
    query = "What are the visiting hours?"
    results = chatbot.search(query, top_k=1)
    
    # Set a confidence threshold (cosine similarity)
    # Higher threshold = more strict (only very similar results)
    # Lower threshold = more lenient (accepts less similar results)
    confidence_threshold = 0.5
    
    if results and results[0]['score'] >= confidence_threshold:
        print(f"\nQuery: {query}")
        print(f"Answer: {results[0]['answer']}")
        print(f"Confidence: {results[0]['score']:.4f} (above threshold {confidence_threshold})")
    else:
        print(f"\nQuery: {query}")
        print("No confident answer found. Escalating to human agent...")

def example_custom_faq():
    """Example: How to add custom FAQs programmatically."""
    print("="*60)
    print("Example 5: Adding Custom FAQs (requires rebuilding)")
    print("="*60)
    
    import json
    
    # Load existing FAQs
    with open('faq_data.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Add a new FAQ
    new_faq = {
        "question": "What is the hospital's phone number?",
        "answer": "You can reach us at +1-234-567-8900 for general inquiries."
    }
    
    data['faqs'].append(new_faq)
    
    # Save updated FAQs
    with open('faq_data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print("\nAdded new FAQ. Reinitialize chatbot to use it:")
    print("  chatbot = LMCChatbot()  # This will rebuild the vector database")

def main():
    """Run all examples."""
    try:
        print("\n" + "="*60)
        print("LMC Hospital Chatbot - Usage Examples")
        print("="*60 + "\n")
        
        # Run examples
        example_basic_usage()
        print("\n")
        
        example_multiple_results()
        print("\n")
        
        example_batch_queries()
        print("\n")
        
        example_with_threshold()
        print("\n")
        
        example_custom_faq()
        
        print("\n" + "="*60)
        print("All examples completed!")
        print("="*60)
        
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()

