#!/bin/bash

# Mental Health Chatbot Launcher Script
echo "🤖 Starting Nexas - Mental Health Chatbot..."
echo "🔄 Activating virtual environment..."

# Check if we're in a virtual environment
if [[ -n "$VIRTUAL_ENV" ]]; then
    echo "✅ Virtual environment is active: $VIRTUAL_ENV"
else
    echo "⚠️  Warning: No virtual environment detected. Make sure to activate it first!"
    echo "   Run: source your_venv/bin/activate"
fi

# Check if required packages are installed
echo "🔍 Checking dependencies..."
python -c "import streamlit, torch, nltk" 2>/dev/null && echo "✅ All dependencies are installed" || echo "❌ Missing dependencies. Run: pip install -r requirements.txt"

# Check if model file exists
if [[ -f "data.pth" ]]; then
    echo "✅ Model file found"
else
    echo "❌ Model file not found. Please train the model first:"
    echo "   Run: python train.py"
    exit 1
fi

echo ""
echo "🚀 Launching Streamlit app..."
echo "📱 The app will open in your default browser"
echo "🌐 URL: http://localhost:8501"
echo ""
echo "To stop the app, press Ctrl+C"
echo ""

# Launch the app with the improved interface
streamlit run app.py --server.port 8501 --server.headless false 