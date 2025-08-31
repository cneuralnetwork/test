import random
import json
import torch
import streamlit as st
import time as t
import os
from model import NeuralNet
from nltk_utils import bag_of_words, tokenize

# Page configuration
st.set_page_config(
    page_title="Mental Health Chatbot - Nexas", 
    page_icon="💙",
    layout="centered",
    initial_sidebar_state="auto"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        color: #4F8BF9;
        font-size: 2.5rem;
        margin-bottom: 1rem;
    }
    .sub-header {
        text-align: center;
        color: #6C757D;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    .chat-container {
        background-color: #F8F9FA;
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">💙 Nexas - Mental Health Chatbot</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Your caring companion for mental wellness 🤗</p>', unsafe_allow_html=True)

# Initialize the chatbot
@st.cache_resource
def load_model():
    """Load the trained model and data"""
    try:
        # Get the current directory
        current_dir = os.path.dirname(os.path.abspath(__file__))
        
        # Load intents
        intents_path = os.path.join(current_dir, 'intents.json')
        with open(intents_path, encoding='utf-8') as f:
            intents = json.load(f)
        
        # Load model data
        model_path = os.path.join(current_dir, 'data.pth')
        if not os.path.exists(model_path):
            st.error("❌ Model file not found. Please train the model first by running: `python train.py`")
            st.stop()
            
        data = torch.load(model_path, map_location=torch.device('cpu'))
        
        # Model parameters
        input_size = data["input_size"]
        output_size = data["output_size"]
        hidden_size = data["hidden_size"]
        model_state = data["model_state"]
        tags = data["tags"]
        all_words = data["all_words"]
        
        # Load the neural network
        device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        model = NeuralNet(input_size, hidden_size, output_size).to(device)
        model.load_state_dict(model_state)
        model.eval()
        
        return model, intents, tags, all_words, device, input_size
        
    except Exception as e:
        st.error(f"❌ Error loading model: {str(e)}")
        st.info("💡 Make sure you have trained the model by running: `python train.py`")
        st.stop()

# Load model and data
model, intents, tags, all_words, device, input_size = load_model()

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! I'm Nexas, your mental health companion. How are you feeling today? 😊",
            "avatar": "💙"
        }
    ]

# Sidebar with information
with st.sidebar:
    st.markdown("### About Nexas 💙")
    st.info(
        "Nexas is your caring mental health chatbot designed to provide support, "
        "motivation, and a listening ear whenever you need it. "
        "\n\n🌟 **Features:**\n"
        "- Emotional support\n"
        "- Motivation & inspiration\n"
        "- Relaxation techniques\n"
        "- Music suggestions\n"
        "- Jokes to lighten your mood"
    )
    
    st.markdown("### Quick Actions")
    if st.button("🔄 Clear Chat"):
        st.session_state.messages = [
            {
                "role": "assistant", 
                "content": "Chat cleared! How can I help you today? 😊",
                "avatar": "💙"
            }
        ]
        st.rerun()
    
    st.markdown("### Tips")
    st.success("💡 Try saying:\n- 'I feel sad'\n- 'Motivate me'\n- 'Tell me a joke'\n- 'I need music'\n- 'Help me relax'")

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar=message.get("avatar", None)):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Type your message here... 💭")

if user_input:
    # Check for quit command
    if user_input.lower().strip() in ["quit", "bye", "goodbye", "exit"]:
        st.balloons()
        st.success("Thanks for chatting! Take care and remember - you're stronger than you think! 💙")
        st.stop()
    
    # Add user message to chat
    st.session_state.messages.append({
        "role": "user",
        "content": user_input,
        "avatar": "👤"
    })
    
    # Display user message
    with st.chat_message("user", avatar="👤"):
        st.markdown(user_input)
    
    # Generate bot response
    with st.chat_message("assistant", avatar="💙"):
        with st.spinner("Thinking..."):
            try:
                # Tokenize and create bag of words
                sentence = tokenize(user_input)
                X = bag_of_words(sentence, all_words)
                X = X.reshape(1, input_size)
                X = torch.from_numpy(X).to(device)
                
                # Get prediction
                output = model(X)
                _, predicted = torch.max(output, dim=1)
                tag = tags[predicted.item()]
                probs = torch.softmax(output, dim=1)
                prob = probs[0][predicted.item()]
                
                # Generate response based on confidence
                if prob.item() > 0.75:
                    for intent in intents["intents"]:
                        if tag == intent["tag"]:
                            response = random.choice(intent["responses"])
                            break
                else:
                    response = "I understand you're sharing something important with me. Could you help me understand better by rephrasing that? I'm here to listen and support you. 💙"
                
                # Display response with typing effect
                message_placeholder = st.empty()
                full_response = ""
                
                for chunk in response.split():
                    full_response += chunk + " "
                    t.sleep(0.05)
                    message_placeholder.markdown(full_response + "▌")
                
                message_placeholder.markdown(full_response)
                
            except Exception as e:
                response = "I'm experiencing some technical difficulties. Please try again in a moment. I'm here for you! 💙"
                st.error(f"Error: {str(e)}")
    
    # Add bot response to chat history
    st.session_state.messages.append({
        "role": "assistant",
        "content": response,
        "avatar": "💙"
    })

# Footer
st.markdown("---")
st.markdown(
    '<p style="text-align: center; color: #6C757D; font-size: 0.9rem;">'
    'Remember: If you\'re experiencing a mental health crisis, please reach out to a mental health professional or emergency services immediately.'
    '</p>', 
    unsafe_allow_html=True
) 