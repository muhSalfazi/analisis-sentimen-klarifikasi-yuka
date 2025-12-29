#!/bin/bash

echo "🚀 Installing Sentiment Analysis Dependencies..."
echo "================================================"

# Upgrade pip
pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt

# Download NLTK data
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"

echo ""
echo "✅ Installation Complete!"
echo "================================================"
echo "Run: jupyter notebook sentiment_analysis.ipynb"
