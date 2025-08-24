import gradio as gr
import random

class OjasAI:
    def __init__(self):
        self.name = "Ojas"
        self.empathetic_responses = [
            "I hear you, and I want you to know that your feelings are valid.",
            "That sounds really challenging. I'm here to listen and support you.",
            "I can sense this is difficult for you. Would you like to talk more about it?",
            "Your experience matters, and I'm here to help you through this.",
            "I understand this might be overwhelming. Let's take it one step at a time.",
            "Thank you for sharing this with me. It takes courage to open up.",
            "I'm here to support you, no matter what you're going through.",
            "Your feelings are important, and I want to help you feel better.",
            "This sounds like it's really affecting you. How can I best support you right now?",
            "I appreciate you trusting me with this. Let's work through it together."
        ]
        
        self.greeting_responses = [
            f"Hello! I'm {self.name}, your AI mental health companion. How are you feeling today?",
            f"Hi there! I'm {self.name}. I'm here to listen and support you. What's on your mind?",
            f"Welcome! I'm {self.name}, and I'm here to help you feel better. How can I assist you today?",
            f"Greetings! I'm {self.name}, your empathetic AI friend. What would you like to talk about?"
        ]
        
        self.conversation_history = []

    def get_response(self, user_input, history):
        """Generate a response based on user input"""
        if not history:  # First message
            response = random.choice(self.greeting_responses)
        else:
            # For now, use static empathetic responses
            response = random.choice(self.empathetic_responses)
        
        # Add to conversation history
        self.conversation_history.append({
            "user": user_input,
            "bot": response,
            "timestamp": "now"  # We'll improve this later
        })
        
        return response

def create_chatbot():
    """Create and return the chatbot interface"""
    ojas = OjasAI()
    
    def chat_response(message, history):
        """Handle chat responses"""
        if not message.strip():
            return "", history
        
        response = ojas.get_response(message, history)
        # Add both user message and bot response to history
        history.append([message, response])
        return "", history
    
    # Create the Gradio interface
    with gr.Blocks(
        title="Ojas AI - Your Mental Health Companion",
        theme=gr.themes.Soft(
            primary_hue="blue",
            secondary_hue="green",
            neutral_hue="slate"
        )
    ) as demo:
        gr.Markdown(
            """
            # 🌟 Ojas AI - Your Empathetic Mental Health Companion
            
            Welcome to Ojas AI, where empathy meets technology. I'm here to listen, support, and help you feel better.
            
            **How to use:**
            - Simply type your message below
            - Share your thoughts, feelings, or concerns
            - I'll respond with empathy and support
            
            *This is a basic version - more features coming soon!*
            """
        )
        
        chatbot = gr.Chatbot(
            height=400,
            label="Chat with Ojas",
            show_label=True,
            container=True,
            type="tuples"  # Explicitly set to avoid warnings
        )
        
        # Create input row with textbox and send button
        with gr.Row():
            msg = gr.Textbox(
                placeholder="Type your message here...",
                label="Your Message",
                show_label=True,
                lines=2,
                scale=4  # Take up most of the row
            )
            send_btn = gr.Button("Send", variant="primary", size="lg")
        
        # Create button row
        with gr.Row():
            clear = gr.Button("Clear Chat", variant="secondary")
        
        # Set up event handlers for message format
        msg.submit(chat_response, [msg, chatbot], [msg, chatbot])
        send_btn.click(chat_response, [msg, chatbot], [msg, chatbot])
        clear.click(lambda: ([], ""), outputs=[chatbot, msg])
        
        gr.Markdown(
            """
            ---
            **About Ojas AI:**
            - Built with empathy and care
            - Your 24/7 mental health companion
            - Safe space to express yourself
            """
        )
    
    return demo

if __name__ == "__main__":
    # Create and launch the chatbot
    demo = create_chatbot()
    
    # Try different ports if 7860 is busy
    ports_to_try = [7860, 7861, 7862, 7863, 7864]
    
    for port in ports_to_try:
        try:
            print(f"🌟 Starting Ojas AI on port {port}...")
            demo.launch(
                server_name="0.0.0.0",
                server_port=port,
                share=False,
                show_error=True,
                quiet=False
            )
            break
        except OSError as e:
            if "address already in use" in str(e).lower() or "10048" in str(e):
                print(f"⚠️  Port {port} is busy, trying next port...")
                continue
            else:
                raise e
