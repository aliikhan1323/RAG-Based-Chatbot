"""
Life Care Medical Hospital (LMC) Chatbot
A simple chatbot using Hugging Face sentence transformers and FAISS vector database.

This script demonstrates:
1. Loading a pretrained sentence transformer model
2. Creating embeddings for FAQ data
3. Setting up a FAISS vector database
4. Performing similarity search for user queries
5. Returning the most relevant answer
"""

import json
import os
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss

class LMCChatbot:
    """
    A chatbot class for Life Care Medical Hospital that uses semantic search
    to answer patient queries.
    """
    
    def __init__(self, model_name='all-MiniLM-L6-v2', faq_file='faq_data.json'):
        """
        Initialize the chatbot with a pretrained model and FAQ data.
        
        Args:
            model_name: Name of the Hugging Face sentence transformer model.
                       'all-MiniLM-L6-v2' is lightweight and CPU-friendly.
            faq_file: Path to JSON file containing FAQ data
        """
        print(f"Loading pretrained model: {model_name}...")
        # Load the sentence transformer model
        # This model is lightweight and works well on CPU
        self.model = SentenceTransformer(model_name)
        print("Model loaded successfully!")
        
        # Load FAQ data
        print(f"Loading FAQ data from {faq_file}...")
        self.faq_data = self._load_faq_data(faq_file)
        print(f"Loaded {len(self.faq_data)} FAQs")
        
        # Initialize vector database
        self.index = None
        self.embeddings = None
        self._build_vector_database()
        print("Vector database built successfully!")
    
    def _load_faq_data(self, faq_file):
        """
        Load FAQ data from a JSON file.
        
        Args:
            faq_file: Path to JSON file
            
        Returns:
            List of FAQ dictionaries with 'question' and 'answer' keys
        """
        if not os.path.exists(faq_file):
            raise FileNotFoundError(f"FAQ file not found: {faq_file}")
        
        with open(faq_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        return data.get('faqs', [])
    
    def _build_vector_database(self):
        """
        Create embeddings for all FAQ questions and build a FAISS index
        for fast similarity search.
        """
        # Extract all questions from FAQ data
        questions = [faq['question'] for faq in self.faq_data]
        
        print("Creating embeddings for FAQ questions...")
        # Generate embeddings for all questions
        # This converts text into numerical vectors that capture semantic meaning
        self.embeddings = self.model.encode(
            questions,
            show_progress_bar=True,
            convert_to_numpy=True
        )
        
        # Get the dimension of embeddings (e.g., 384 for all-MiniLM-L6-v2)
        dimension = self.embeddings.shape[1]
        
        # Create a FAISS index
        # L2 (Euclidean) distance is used for similarity search
        # This is CPU-friendly and works well for semantic search
        self.index = faiss.IndexFlatL2(dimension)
        
        # Normalize embeddings for cosine similarity (optional but often better)
        # FAISS IndexFlatIP with normalized vectors = cosine similarity
        faiss.normalize_L2(self.embeddings)
        self.index = faiss.IndexFlatIP(dimension)  # Inner product for cosine similarity
        
        # Add embeddings to the index
        self.index.add(self.embeddings.astype('float32'))
        
        print(f"Vector database created with {self.index.ntotal} entries")
    
    def search(self, query, top_k=3):
        """
        Search for the most relevant FAQ answers based on user query.
        
        Args:
            query: User's question/query
            top_k: Number of top results to return (default: 3)
            
        Returns:
            List of dictionaries containing 'question', 'answer', and 'score'
        """
        # Convert user query to embedding
        query_embedding = self.model.encode([query], convert_to_numpy=True)
        
        # Normalize query embedding (same as we did for FAQ embeddings)
        faiss.normalize_L2(query_embedding)
        
        # Search for similar embeddings in the database
        # Returns distances and indices of top_k most similar FAQs
        distances, indices = self.index.search(
            query_embedding.astype('float32'),
            top_k
        )
        
        # Retrieve the relevant FAQs
        results = []
        for idx, distance in zip(indices[0], distances[0]):
            if idx < len(self.faq_data):
                results.append({
                    'question': self.faq_data[idx]['question'],
                    'answer': self.faq_data[idx]['answer'],
                    'score': float(distance)  # Higher score = more similar
                })
        
        return results
    
    def get_answer(self, query, top_k=1):
        """
        Get the best answer for a user query.
        
        Args:
            query: User's question/query
            top_k: Number of top results to consider (default: 1)
            
        Returns:
            The most relevant answer as a string
        """
        results = self.search(query, top_k=top_k)
        
        if results:
            return results[0]['answer']
        else:
            return "I'm sorry, I couldn't find a relevant answer. Please contact our reception at +1-234-567-8900 for assistance."
    
    def chat(self):
        """
        Interactive chat interface for the chatbot.
        """
        print("\n" + "="*60)
        print("Welcome to Life Care Medical Hospital (LMC) Chatbot!")
        print("Ask me anything about our services, timings, doctors, or appointments.")
        print("Type 'quit' or 'exit' to end the conversation.")
        print("="*60 + "\n")
        
        while True:
            # Get user input
            user_query = input("You: ").strip()
            
            # Check for exit commands
            if user_query.lower() in ['quit', 'exit', 'bye']:
                print("Chatbot: Thank you for contacting Life Care Medical Hospital. Have a great day!")
                break
            
            if not user_query:
                continue
            
            # Get answer from chatbot
            print("\nChatbot: Searching for relevant information...")
            results = self.search(user_query, top_k=3)
            
            if results:
                # Display the best answer
                print(f"\nChatbot: {results[0]['answer']}")
                
                # Optionally show other relevant results
                if len(results) > 1 and results[0]['score'] < 0.7:
                    print("\nOther relevant information:")
                    for i, result in enumerate(results[1:], 1):
                        print(f"  {i}. {result['question']}")
                        print(f"     {result['answer']}\n")
            else:
                print("\nChatbot: I'm sorry, I couldn't find a relevant answer. Please contact our reception at +1-234-567-8900 for assistance.")
            
            print("\n" + "-"*60 + "\n")


def main():
    """
    Main function to run the chatbot.
    """
    try:
        # Initialize the chatbot
        chatbot = LMCChatbot()
        
        # Start interactive chat
        chatbot.chat()
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Please make sure faq_data.json exists in the same directory.")
    except Exception as e:
        print(f"An error occurred: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

