# 🚨 Operation Ditwah - Crisis Intelligence Pipeline

A practical implementation of advanced prompt engineering techniques using Claude AI (Anthropic) for crisis message classification, scenario analysis, and flood incident reporting.

## 🎯 Project Overview

**Operation Ditwah** is a crisis intelligence pipeline that demonstrates real-world applications of AI prompt engineering. The system processes emergency messages, analyzes crisis scenarios, and generates structured reports to aid disaster response efforts.

This project showcases:
- **Few-Shot Learning** for message classification
- **Temperature Control** for consistent vs. creative outputs
- **Chain-of-Thought (CoT)** reasoning for step-by-step analysis
- **Tree-of-Thought (ToT)** for exploring multiple solution paths
- **Token Economics** for cost optimization
- **Structured Data Extraction** using Pydantic validation

## 🛠️ Technologies Used

- **Python 3.x**
- **Anthropic Claude AI** - Advanced language model
- **Pandas** - Data manipulation and Excel generation
- **Pydantic** - Data validation and modeling
- **OpenPyXL** - Excel file handling

## 📋 Prerequisites

- Python 3.8 or higher
- Anthropic API key ([Get one here](https://console.anthropic.com))
- pip package manager

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone <repository-url>
cd "Project 01"
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Set API Key
**Windows (PowerShell):**
```powershell
$env:ANTHROPIC_API_KEY='your-api-key-here'
```

**Linux/Mac:**
```bash
export ANTHROPIC_API_KEY='your-api-key-here'
```

### 4. Run the Pipeline
```bash
# Optional: Run learning examples first
python simple_examples.py

# Run the main pipeline
python crisis_pipeline.py
```

## 📂 Project Structure

```
Project 01/
├── README.md                      # This file
├── crisis_pipeline.py             # Main pipeline (all 5 parts)
├── simple_examples.py             # Learning demonstrations
├── requirements.txt               # Python dependencies
│
├── data/                          # Input data files
│   ├── Sample Messages.txt        # Crisis messages for classification
│   ├── Scenarios.txt              # Scenarios for temperature testing
│   ├── Incidents.txt              # Incidents for CoT/ToT analysis
│   └── News Feed.txt              # News articles for extraction
│
└── output/                        # Generated outputs
    ├── classified_messages.xlsx   # Part 1 output
    └── flood_report.xlsx          # Part 5 output
```

## 🔧 Pipeline Components

### Part 1: Few-Shot Message Classification
- **Input**: Crisis messages from social media/SMS
- **Technique**: Few-shot prompting with examples
- **Output**: `classified_messages.xlsx` with categories (Emergency, Alert, Info, Spam)

### Part 2: Temperature Stress Test
- **Input**: Crisis scenarios
- **Technique**: Testing temperature variations (0.0, 0.5, 1.0)
- **Purpose**: Demonstrate consistency vs. creativity tradeoffs
- **Output**: Console comparison

### Part 3: Chain-of-Thought & Tree-of-Thought
- **Input**: Complex rescue incidents
- **Technique**: CoT for scoring, ToT for exploring rescue strategies
- **Purpose**: Step-by-step reasoning and alternative path exploration
- **Output**: Console analysis with scores and routes

### Part 4: Token Economics
- **Input**: Generated long messages
- **Technique**: Token counting, truncation, and blocking
- **Purpose**: Demonstrate cost optimization strategies
- **Output**: Console token analysis

### Part 5: News Feed Extraction
- **Input**: Unstructured news articles
- **Technique**: RAG-style extraction with Pydantic validation
- **Output**: `flood_report.xlsx` with structured crisis data

## 📊 Output Files

### classified_messages.xlsx
Structured classification of crisis messages:
- Message text
- Category (Emergency/Alert/Info/Spam)
- Priority level
- Metadata

### flood_report.xlsx
Extracted crisis incidents:
- District
- Flood level (meters)
- Victim count
- Main needs
- Status (Critical/Warning/Stable)

## 💡 Skills Demonstrated

| Technique | Description | Real-World Use Case |
|-----------|-------------|---------------------|
| **Few-Shot Prompting** | Teaching AI by example | Content moderation, email classification |
| **Temperature Control** | Balancing determinism vs. creativity | Customer support vs. creative writing |
| **Chain of Thought** | Step-by-step reasoning | Medical diagnosis, legal analysis |
| **Tree of Thought** | Exploring alternatives | Chess moves, strategic planning |
| **Token Economics** | Cost optimization | Production API usage, budget management |
| **Pydantic Validation** | Structured data extraction | API responses, form validation |

## 🎓 Learning Path

### For Beginners
1. Run `simple_examples.py` to see each concept in isolation
2. Read the console output carefully
3. Modify examples and observe changes
4. Run `crisis_pipeline.py` to see integration

### For Advanced Users
- Experiment with different few-shot examples
- Try various temperature settings
- Modify the CoT/ToT prompts
- Add new data validation models
- Optimize token usage strategies

## ⚙️ Configuration

### Adjusting Temperature
Edit `crisis_pipeline.py` in Part 2:
```python
temperatures = [0.0, 0.5, 1.0]  # Modify these values
```

### Customizing Few-Shot Examples
Modify the examples in Part 1 of `crisis_pipeline.py`:
```python
examples = [
    {"message": "...", "category": "..."},
    # Add more examples here
]
```

## 💰 Cost Estimate

- **simple_examples.py**: ~$0.01 USD
- **crisis_pipeline.py**: ~$0.05-0.10 USD
- **Total**: ~$0.06-0.11 USD per complete run

## 🐛 Troubleshooting

### API Key Not Found
```
⚠️ WARNING: ANTHROPIC_API_KEY not found in environment variables
```
**Solution**: Set the environment variable as shown in Quick Start

### Module Not Found
```
ModuleNotFoundError: No module named 'anthropic'
```
**Solution**: Run `pip install -r requirements.txt`

### File Not Found
```
FileNotFoundError: [Errno 2] No such file or directory: 'data/...'
```
**Solution**: Ensure you're running from the project root directory

## 🔍 Example Output

```
╔══════════════════════════════════════════════════════════════════════════════╗
║               OPERATION DITWAH - CRISIS INTELLIGENCE PIPELINE                ║
║                      AI Engineer Essentials - Mini Project 0                 ║
╚══════════════════════════════════════════════════════════════════════════════╝

Part 1: Few-Shot Message Classification
========================================
Processing 100 messages...
✓ Generated: output/classified_messages.xlsx

Part 2: Temperature Stress Test
========================================
Testing temperatures: 0.0, 0.5, 1.0...
...

✓ ALL PARTS COMPLETED!
Generated files:
  1. output/classified_messages.xlsx
  2. output/flood_report.xlsx
```

## 🌟 Real-World Applications

These techniques are actively used in:
- **Emergency Response Systems** - Classifying crisis messages
- **Customer Support** - Ticket categorization and routing
- **Content Moderation** - Filtering harmful content
- **Medical AI** - Diagnostic reasoning chains
- **Financial Analysis** - Multi-step decision making
- **Legal Tech** - Document analysis and extraction

## 📝 License

This project is for educational purposes as part of the AI Engineer Essentials bootcamp.

## 🤝 Contributing

This is a learning project. Feel free to fork and experiment with:
- Different prompt techniques
- Additional crisis scenarios
- New data validation models
- Alternative output formats
- Performance optimizations

## 📧 Contact

Contact me through:
- **GitHub**: [github.com/isuruigi](https://github.com/isuruigi)
- **LinkedIn**: [linkedin.com/in/isuruig](https://www.linkedin.com/in/isuruig)

For questions about prompt engineering techniques demonstrated in this project, refer to the [Anthropic documentation](https://docs.anthropic.com).

---

**Built with ❤️ for crisis response and AI learning**
