# TyrtamAI

**TyrtamAI** is an autonomous AI assistant for gardening, plant care, and agriculture.

## About

TyrtamAI uses artificial intelligence (LLM) to help gardeners and farmers. The program answers questions about growing plants, diagnosing diseases, planning plantings, garden care, and much more.

### Features:
- Plant care consultations
- Disease and pest diagnosis
- Seasonal work planning
- Watering and fertilizing recommendations
- Seasonal preparation tips
- Landscape design assistance

## Quick Start

### Requirements:
- Python 3.8+
- Internet connection
- OpenAI API key (get at [platform.openai.com](https://platform.openai.com))

### Installation and Launch:

1. **Double-click `start.bat`** - the program will automatically install dependencies and launch.

   Or manually:
   ```bash
   pip install -r requirements.txt
   python main.py
   ```

2. Ask gardening questions!

## Project Structure

```
TyrtamAIAgent/
- main.py           - Main file with GUI interface
- ai_engine.py      - LLM API integration module
- requirements.txt  - Python dependencies
- start.bat         - Quick launch (Windows)
- install.bat       - Install dependencies (Windows)
- README.md         - Documentation
```

## Technologies

- **Python** - main language
- **Tkinter** - graphical interface
- **OpenAI API** - language model (GPT)
