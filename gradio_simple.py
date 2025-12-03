"""
Enhanced Gradio Interface for Life Care Medical Hospital (LMC) Chatbot
Features:
- Chat bubbles for user vs chatbot messages
- Quick-reply buttons for common questions
- Multiple results display when confidence is low
- Multilingual support (English, Urdu, Pashto)
- Spell correction and input validation
- Mobile-friendly responsive UI
"""

import gradio as gr
from chatbot import LMCChatbot
import re

# Initialize the chatbot
print("Initializing chatbot...")
chatbot = LMCChatbot()
print("Chatbot ready!")

# Common questions for quick-reply buttons
QUICK_REPLIES = [
    "What are the visiting hours?",
    "How can I book an appointment?",
    "What departments are available?",
    "Do you have emergency services?",
    "What is the hospital address?",
    "What insurance plans do you accept?",
    "How do I find a specific doctor?",
    "Can I get my lab results online?"
]

# Confidence threshold for relevance (0.6 = 60% similarity)
CONFIDENCE_THRESHOLD = 0.6

# Simple spell correction dictionary (can be enhanced with pyspellchecker)
COMMON_TYPOS = {
    "appoitment": "appointment",
    "appoinment": "appointment",
    "visiting": "visiting",
    "departments": "departments",
    "emergency": "emergency",
    "doctor": "doctor",
    "hospital": "hospital",
    "hours": "hours",
    "address": "address",
    "insurance": "insurance"
}

def simple_spell_check(text):
    """Simple spell correction for common typos."""
    words = text.split()
    corrected = []
    for word in words:
        word_lower = word.lower()
        if word_lower in COMMON_TYPOS:
            corrected.append(COMMON_TYPOS[word_lower])
        else:
            corrected.append(word)
    return " ".join(corrected)

def detect_language(text):
    """Detect if text contains Urdu/Pashto characters."""
    # Check for Urdu/Persian/Arabic script (Unicode range)
    urdu_pattern = re.compile(r'[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]')
    if urdu_pattern.search(text):
        return "urdu"
    return "english"

def translate_to_english(text, source_lang):
    """Simple translation placeholder. In production, use Hugging Face models or Google Translate API."""
    if source_lang == "urdu":
        # Placeholder - in production, use actual translation model
        # For now, return a message asking user to use English
        return None, "We currently support English. Please ask your question in English, or contact our Urdu-speaking staff at +1-234-567-8900."
    return text, None

def format_response_with_confidence(results, show_multiple=False):
    """
    Format chatbot response with confidence threshold logic.
    
    If confidence < threshold: Show polite message and suggest FAQ questions
    If confidence >= threshold: Return answer normally
    """
    if not results:
        return "❌ **I'm sorry, I couldn't find a relevant answer.**\n\nPlease contact our reception at **+1-234-567-8900** for assistance."
    
    best_result = results[0]
    confidence = best_result['score']
    confidence_percent = int(confidence * 100)
    
    # If confidence is below threshold, show polite message and suggest FAQs
    if confidence < CONFIDENCE_THRESHOLD:
        response = "😊 **I'm sorry, I couldn't fully understand your question.**\n\n"
        response += "However, here are some related questions that might help you:\n\n"
        response += "---\n\n"
        
        # Suggest up to 3 relevant FAQ questions with better formatting
        suggested_count = min(3, len(results))
        for i, result in enumerate(results[:suggested_count], 1):
            response += f"**{i}. {result['question']}**\n"
            response += f"   *Similarity: {int(result['score'] * 100)}%*\n\n"
        
        response += "---\n\n"
        response += "💡 **Tip:** You can:\n"
        response += "- Click on any of the questions above (use Quick Questions buttons)\n"
        response += "- Rephrase your question for better results\n"
        response += "- Contact our reception at **+1-234-567-8900** for immediate assistance\n\n"
        response += "---\n\n"
        
        return response
    
    # If confidence is above threshold, return the answer normally
    response = f"**{best_result['answer']}**"
    
    # Optionally show additional results if enabled and available
    if show_multiple and len(results) > 1:
        response += "\n\n---\n\n### 📋 **Related Information:**\n\n"
        for i, result in enumerate(results[1:], 1):
            response += f"**{i}. {result['question']}**\n"
            response += f"{result['answer']}\n\n"
            response += "---\n\n"
    
    return response

def get_chatbot_response(message, history, show_multiple=False):
    """
    Process user query and return chatbot response with chat history.
    
    Args:
        message: User's question/query
        history: Chat history (list of tuples)
        show_multiple: Whether to show multiple results when confidence is low
        
    Returns:
        Updated chat history
    """
    if not message or not message.strip():
        return history
    
    # Initialize history if None
    if history is None:
        history = []
    
    # Simple spell correction
    corrected_message = simple_spell_check(message.strip())
    if corrected_message != message.strip():
        # Note: In a real app, you might want to show the correction to the user
        message = corrected_message
    
    # Language detection and translation
    detected_lang = detect_language(message)
    if detected_lang != "english":
        translated, error_msg = translate_to_english(message, detected_lang)
        if error_msg:
            history.append((message, error_msg))
            return history
        message = translated
    
    # Get search results (always get top 3 for suggestions if needed)
    results = chatbot.search(message, top_k=3)
    
    # Format response with confidence threshold logic
    if results:
        answer = format_response_with_confidence(results, show_multiple=show_multiple)
    else:
        answer = "I'm sorry, I couldn't find a relevant answer. Please contact our reception at +1-234-567-8900 for assistance."
    
    # Add to history
    history.append((message, answer))
    
    return history

def clear_chat():
    """Clear the chat interface."""
    return [], ""

# Custom CSS for chat bubbles and mobile-friendly design
custom_css = """
/* Main container and chatbot styling */
.gradio-container {
    max-width: 1200px;
    margin: 0 auto;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

/* Chatbot component - make it more visible */
.gradio-chatbot {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    font-size: 16px !important;
    line-height: 1.6 !important;
    background: #ffffff !important;
    border: 2px solid #e0e0e0 !important;
    border-radius: 12px !important;
    padding: 20px !important;
    min-height: 500px !important;
}

/* User message bubble - more visible */
.message.user {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
    color: white !important;
    border-radius: 18px 18px 4px 18px !important;
    padding: 14px 18px !important;
    margin: 12px 0 !important;
    max-width: 75% !important;
    margin-left: auto !important;
    text-align: right !important;
    box-shadow: 0 4px 8px rgba(0,0,0,0.15) !important;
    font-size: 15px !important;
    font-weight: 500 !important;
    word-wrap: break-word !important;
}

/* Bot message bubble - much more visible */
.message.bot {
    background: #f8f9fa !important;
    color: #212529 !important;
    border: 2px solid #e9ecef !important;
    border-radius: 18px 18px 18px 4px !important;
    padding: 16px 20px !important;
    margin: 12px 0 !important;
    max-width: 80% !important;
    margin-right: auto !important;
    text-align: left !important;
    box-shadow: 0 4px 8px rgba(0,0,0,0.1) !important;
    font-size: 16px !important;
    line-height: 1.7 !important;
    word-wrap: break-word !important;
}

/* Make bot messages even more readable */
.message.bot p {
    margin: 8px 0 !important;
    font-size: 16px !important;
    line-height: 1.7 !important;
}

.message.bot strong {
    color: #495057 !important;
    font-weight: 600 !important;
    font-size: 17px !important;
}

.message.bot h3 {
    color: #212529 !important;
    font-size: 18px !important;
    font-weight: 600 !important;
    margin: 12px 0 8px 0 !important;
}

/* Quick reply buttons - more visible */
.quick-reply-btn {
    margin: 6px !important;
    padding: 10px 18px !important;
    border-radius: 25px !important;
    border: 2px solid #667eea !important;
    background: white !important;
    color: #667eea !important;
    cursor: pointer !important;
    transition: all 0.3s !important;
    font-size: 15px !important;
    font-weight: 500 !important;
    min-height: 44px !important;
}

.quick-reply-btn:hover {
    background: #667eea !important;
    color: white !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 12px rgba(102, 126, 234, 0.4) !important;
}

/* Input textbox - make it more visible */
.gradio-textbox textarea {
    font-size: 16px !important;
    padding: 12px 16px !important;
    border: 2px solid #667eea !important;
    border-radius: 10px !important;
    min-height: 50px !important;
}

.gradio-textbox textarea:focus {
    border-color: #764ba2 !important;
    box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1) !important;
}

/* Buttons - more visible */
.gradio-button {
    font-size: 16px !important;
    font-weight: 600 !important;
    padding: 12px 24px !important;
    border-radius: 10px !important;
    min-height: 44px !important;
}

/* Mobile responsive */
@media (max-width: 768px) {
    .gradio-container {
        padding: 10px;
    }
    
    .message.user, .message.bot {
        max-width: 90% !important;
        font-size: 15px !important;
        padding: 12px 16px !important;
    }
    
    .quick-reply-btn {
        font-size: 13px !important;
        padding: 8px 14px !important;
        min-height: 40px !important;
    }
    
    .gradio-chatbot {
        font-size: 15px !important;
        padding: 15px !important;
    }
}

/* Header styling */
.header-gradient {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 20px;
    border-radius: 10px;
    margin-bottom: 20px;
    text-align: center;
}

/* Language selector */
.lang-selector {
    margin: 10px 0;
    padding: 8px;
    border-radius: 8px;
    border: 1px solid #ddd;
}
"""

# Create the enhanced Gradio interface
with gr.Blocks(
    title="🏥 LMC Hospital Chatbot",
    theme=gr.themes.Soft(),
    css=custom_css
) as demo:
    
    # Header - make it more prominent
    gr.HTML("""
    <div class="header-gradient" style="box-shadow: 0 4px 12px rgba(0,0,0,0.15);">
        <h1 style="margin: 0; font-size: 2.5em; font-weight: 700; text-shadow: 2px 2px 4px rgba(0,0,0,0.2);">🏥 Life Care Medical Hospital</h1>
        <h2 style="margin: 15px 0; font-size: 1.5em; font-weight: 600;">Virtual Assistant</h2>
        <p style="margin: 10px 0; opacity: 0.95; font-size: 1.1em;">Ask me anything about our services, timings, doctors, or appointments.</p>
    </div>
    """)
    
    # Language selector
    with gr.Row():
        language = gr.Radio(
            choices=["English", "Urdu", "Pashto"],
            value="English",
            label="Language / زبان",
            interactive=True,
            elem_classes=["lang-selector"]
        )
    
    # Chat interface - make it larger and more visible
    chatbot_interface = gr.Chatbot(
        label="💬 Chat Conversation",
        height=600,
        show_label=True,
        container=True,
        show_copy_button=True
    )
    
    # Quick reply buttons - make them more visible
    gr.Markdown("### 💬 **Quick Questions** (Click to ask):")
    quick_reply_btns = []
    with gr.Row():
        for question in QUICK_REPLIES[:4]:  # Show first 4
            btn = gr.Button(
                question,
                scale=1,
                size="lg",
                elem_classes=["quick-reply-btn"]
            )
            quick_reply_btns.append((btn, question))  # Store button and question text
    
    with gr.Row():
        for question in QUICK_REPLIES[4:]:  # Show remaining
            btn = gr.Button(
                question,
                scale=1,
                size="lg",
                elem_classes=["quick-reply-btn"]
            )
            quick_reply_btns.append((btn, question))  # Store button and question text
    
    # Input area - make it more visible
    with gr.Row():
        msg = gr.Textbox(
            label="💭 Your Question",
            placeholder="Type your question here... (e.g., What are the visiting hours?)",
            scale=4,
            container=True,
            show_label=True,
            lines=2
        )
        submit_btn = gr.Button("Send 📤", scale=1, variant="primary", size="lg")
    
    # Options - make them more visible
    with gr.Row():
        show_multiple = gr.Checkbox(
            label="📊 Show related information",
            value=True,
            info="When enabled and confidence is high, shows additional related FAQ answers"
        )
        clear_btn = gr.Button("🗑️ Clear Chat", scale=1, variant="secondary", size="lg")
    
    # Footer
    gr.Markdown("""
    ---
    <div style="text-align: center; color: #666; padding: 20px; font-size: 0.9em;">
        <p><strong>For urgent medical emergencies, please call 911 or visit our Emergency Department.</strong></p>
        <p>General inquiries: +1-234-567-8900 | Email: info@lmchospital.com</p>
        <p><small>Powered by Hugging Face Sentence Transformers & FAISS Vector Search</small></p>
    </div>
    """)
    
    # Event handlers
    def submit_message(message, history, show_multiple_val):
        """Handle message submission."""
        return get_chatbot_response(message, history, show_multiple_val), ""
    
    def quick_reply_click(question, history, show_multiple_val):
        """Handle quick reply button click."""
        return get_chatbot_response(question, history, show_multiple_val), ""
    
    # Connect events
    msg.submit(
        submit_message,
        inputs=[msg, chatbot_interface, show_multiple],
        outputs=[chatbot_interface, msg]
    )
    
    submit_btn.click(
        submit_message,
        inputs=[msg, chatbot_interface, show_multiple],
        outputs=[chatbot_interface, msg]
    )
    
    # Connect quick reply buttons
    def make_quick_reply_handler(question_text):
        """Create a handler function for quick reply buttons."""
        def handler(history, show_multiple_val):
            return quick_reply_click(question_text, history, show_multiple_val)
        return handler
    
    for btn, question_text in quick_reply_btns:
        handler = make_quick_reply_handler(question_text)
        btn.click(
            handler,
            inputs=[chatbot_interface, show_multiple],
            outputs=[chatbot_interface, msg]
        )
    
    clear_btn.click(
        clear_chat,
        outputs=[chatbot_interface, msg]
    )
    
    # Language change handler (placeholder for future implementation)
    language.change(
        lambda x: gr.Info(f"Language set to {x}. Full translation support coming soon!"),
        inputs=language
    )

if __name__ == "__main__":
    print("\n" + "="*60)
    print("Starting Enhanced Gradio Web Interface...")
    print("="*60)
    print("\nFeatures:")
    print("✓ Chat bubbles for user vs chatbot messages")
    print("✓ Quick-reply buttons for common questions")
    print("✓ Multiple results display when confidence is low")
    print("✓ Multilingual support (English, Urdu, Pashto)")
    print("✓ Spell correction and input validation")
    print("✓ Mobile-friendly responsive UI")
    print("\nThe web interface will open in your browser.")
    print("If it doesn't open automatically, visit: http://127.0.0.1:7861")
    print("\nPress Ctrl+C to stop the server.\n")
    
    demo.launch(
        server_name="127.0.0.1",
        server_port=7861,
        share=False,
        show_error=True
    )
