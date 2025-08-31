# 🤖 Nexas - Mental Health Chatbot

## 🚀 How to Run the Chatbot

### Quick Start (Recommended)

1. **Activate your virtual environment** (if not already active):
   ```bash
   source your_venv_name/bin/activate
   ```

2. **Run the launcher script**:
   ```bash
   ./launch.sh
   ```

3. **Open your browser** and go to: `http://localhost:8501`

### Manual Start

If you prefer to run manually:

1. **Activate virtual environment**:
   ```bash
   source your_venv_name/bin/activate
   ```

2. **Install dependencies** (if not done):
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the app**:
   ```bash
   streamlit run app.py
   ```
   
   Or use the original interface:
   ```bash
   streamlit run chat.py
   ```

## 🛠️ Troubleshooting

### Problem: Model file not found
**Solution**: Train the model first:
```bash
python train.py
```

### Problem: Missing dependencies
**Solution**: Install requirements:
```bash
pip install -r requirements.txt
```

### Problem: NLTK data missing
**Solution**: The app will automatically download required NLTK data on first run.

### Problem: Port already in use
**Solution**: Use a different port:
```bash
streamlit run app.py --server.port 8502
```

## 🎯 Features

- **Emotional Support**: Share your feelings and get supportive responses
- **Motivation**: Get motivational quotes and encouragement
- **Relaxation**: Access breathing exercises and calming techniques
- **Music Suggestions**: Get mood-appropriate music recommendations
- **Jokes**: Lighten your mood with friendly humor
- **Multiple Moods**: Handles sadness, anxiety, anger, happiness, and more

## 💬 How to Use

1. Type your message in the chat input
2. The bot will respond based on your emotional state
3. Try phrases like:
   - "I feel sad"
   - "I need motivation"
   - "Tell me a joke"
   - "Help me relax"
   - "I'm feeling anxious"

## 🔄 Stopping the App

Press `Ctrl+C` in the terminal to stop the Streamlit server.

## 📱 Access

- **Local**: http://localhost:8501
- **Network**: If you want others to access it, use `--server.address 0.0.0.0`

---

**Remember**: This chatbot is for emotional support and motivation. For serious mental health issues, please consult a mental health professional. 