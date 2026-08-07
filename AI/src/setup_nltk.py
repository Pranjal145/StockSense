# setup_nltk.py

import nltk
from pathlib import Path

def setup_nltk():
    """Configure all required NLTK resources"""
    try:
        nltk.download('vader_lexicon', quiet=True)
        nltk.download('punkt', quiet=True)
        print("NLTK resources downloaded successfully")
        return True
    except Exception as e:
        print(f" Error downloading NLTK resources: {e}")
        return False


# Automatically execute if this file is run directly
if __name__ == "__main__":
    setup_nltk()
