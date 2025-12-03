# Life Care Medical Hospital (LMC) Chatbot

A simple, beginner-friendly chatbot for Life Care Medical Hospital that uses Hugging Face pretrained models and vector database for semantic search to answer patient queries.

## Features

- 🤖 Answers queries about hospital services, timings, doctors, departments, appointments
- 🔍 Uses semantic similarity search to find relevant answers
- 💾 Vector database (FAISS) for fast similarity search
- 🌐 **Web interface with Gradio** - User-friendly browser-based chat
- 🖥️ CPU-friendly (no GPU required)
- 📚 Easy to extend with more FAQs

## Technology Stack

- **Sentence Transformers**: For creating text embeddings (converting text to numerical vectors)
- **FAISS**: Facebook AI Similarity Search - Vector database for fast similarity search
- **Gradio**: Web interface framework for easy deployment
- **Hugging Face Models**: Pretrained models for natural language understanding

## Recommended Model

We use **`all-MiniLM-L6-v2`** which is:
- ✅ Lightweight and fast
- ✅ CPU-friendly (no GPU needed)
- ✅ Good performance for semantic similarity
- ✅ 384-dimensional embeddings
- ✅ Trained on 1 billion+ sentence pairs

**Alternative models you can try:**
- `all-mpnet-base-v2` - Better accuracy, slightly slower
- `paraphrase-MiniLM-L6-v2` - Optimized for paraphrase detection
- `multi-qa-MiniLM-L6-cos-v1` - Optimized for Q&A tasks

## Project Structure

```
.
├── chatbot.py          # Main chatbot script (command-line interface)
├── gradio_app.py       # Gradio web interface
├── faq_data.json       # Hospital FAQ data
├── requirements.txt    # Python dependencies
├── test_chatbot.py     # Test script to verify setup
├── example_usage.py    # Example usage demonstrations
└── README.md          # This file
```

## Setup Instructions

### Step 1: Create a Virtual Environment

**On Windows:**
```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1
```

**On macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate
```

### Step 2: Install Dependencies

Once your virtual environment is activated, install all required packages:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

This will install:
- `sentence-transformers` - For creating embeddings
- `faiss-cpu` - Vector database (CPU version)
- `torch` - PyTorch (required by sentence-transformers)
- `transformers` - Hugging Face transformers library
- `gradio` - Web interface framework
- `numpy` - Numerical operations
- `pandas` - Data manipulation (optional, for future extensions)

### Step 3: Run the Chatbot

**Option 1: Web Interface (Recommended)**
```bash
python gradio_app.py
```
This will:
1. Load the pretrained model (first run will download it)
2. Load FAQ data from `faq_data.json`
3. Create embeddings for all FAQs
4. Build the vector database
5. Launch a web interface in your browser (usually at `http://127.0.0.1:7860`)

**Option 2: Command-Line Interface**
```bash
python chatbot.py
```
The chatbot will:
1. Load the pretrained model (first run will download it)
2. Load FAQ data from `faq_data.json`
3. Create embeddings for all FAQs
4. Build the vector database
5. Start an interactive chat session in the terminal

## How It Works

### 1. **Embeddings Creation**
   - Text (questions/answers) is converted into numerical vectors (embeddings)
   - These vectors capture semantic meaning - similar texts have similar vectors
   - Uses a pretrained sentence transformer model

### 2. **Vector Database (FAISS)**
   - All FAQ question embeddings are stored in a FAISS index
   - FAISS enables fast similarity search even with thousands of FAQs
   - Uses cosine similarity to find the most relevant matches

### 3. **Similarity Search**
   - User query is converted to an embedding
   - FAISS searches for the most similar FAQ embeddings
   - Returns the top-k most relevant FAQs

### 4. **Answer Retrieval**
   - The chatbot returns the answer from the most similar FAQ
   - Can optionally show multiple relevant results

## Example Usage

### Web Interface (Gradio)
1. Run `python gradio_app.py`
2. Open your browser to the URL shown (usually `http://127.0.0.1:7860`)
3. Type your questions in the chat interface
4. View example questions and detailed search results

### Command-Line Interface
```
You: What are the visiting hours?
Chatbot: Our visiting hours are from 10:00 AM to 8:00 PM on weekdays and 11:00 AM to 7:00 PM on weekends. Emergency cases are accepted 24/7.

You: How do I book an appointment?
Chatbot: You can book an appointment by calling our reception at +1-234-567-8900, visiting our website, or using our mobile app. Walk-in appointments are also available subject to doctor availability.

You: Do you have emergency services?
Chatbot: Yes, our Emergency Department operates 24/7. We have a dedicated team of emergency physicians and nurses ready to handle all types of medical emergencies.
```

## Customizing the Chatbot

### Adding More FAQs

Edit `faq_data.json` to add more questions and answers:

```json
{
  "faqs": [
    {
      "question": "Your question here?",
      "answer": "Your answer here."
    }
  ]
}
```

### Changing the Model

In `chatbot.py`, modify the model name:

```python
chatbot = LMCChatbot(model_name='all-mpnet-base-v2')
```

### Adjusting Search Results

Change the number of results returned:

```python
results = chatbot.search(query, top_k=5)  # Get top 5 results
```

## Understanding the Code

### Key Components

1. **LMCChatbot Class**: Main chatbot class
   - `__init__()`: Initializes model and loads FAQs
   - `_build_vector_database()`: Creates embeddings and FAISS index
   - `search()`: Performs similarity search
   - `get_answer()`: Returns the best answer
   - `chat()`: Interactive chat interface

2. **Embeddings**: 
   - Convert text to 384-dimensional vectors
   - Similar texts have similar vectors
   - Enables semantic understanding (not just keyword matching)

3. **FAISS Index**:
   - `IndexFlatIP`: Inner product index (for cosine similarity)
   - Fast search even with large datasets
   - CPU-optimized

## Troubleshooting

### Issue: Model download is slow
**Solution**: The model downloads automatically on first run. It's ~80MB and only downloads once.

### Issue: Import errors
**Solution**: Make sure your virtual environment is activated and all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Issue: FAISS installation fails
**Solution**: Try installing with conda instead:
```bash
conda install -c conda-forge faiss-cpu
```

### Issue: Out of memory errors
**Solution**: The default model is lightweight, but if you have issues, try reducing batch size in `_build_vector_database()`.

## Extending the Chatbot

### Future Enhancements

1. **Add a Web Interface**: Use Flask/FastAPI to create a web UI
2. **Add Context Memory**: Remember previous conversation turns
3. **Add Multiple Models**: Use different models for different types of queries
4. **Add Logging**: Track user queries and responses
5. **Add Confidence Thresholds**: Only return answers above a certain similarity score
6. **Use ChromaDB**: Alternative vector database with more features
7. **Add RAG (Retrieval Augmented Generation)**: Combine with LLMs for more natural responses

## Alternative Vector Databases

### ChromaDB (Alternative to FAISS)
```python
import chromadb
from chromadb.config import Settings

# ChromaDB is easier to use and has more features
# Install: pip install chromadb
```

### Pinecone (Cloud-based)
- Good for production deployments
- Handles large-scale vector databases
- Requires API key

## Resources

- [Sentence Transformers Documentation](https://www.sbert.net/)
- [FAISS Documentation](https://github.com/facebookresearch/faiss)
- [Hugging Face Models](https://huggingface.co/models)
- [Vector Database Comparison](https://www.pinecone.io/learn/vector-database/)

## License

This project is for educational purposes. Feel free to modify and extend it for your needs.

## Support

For questions or issues, please contact the development team or refer to the documentation links above.

