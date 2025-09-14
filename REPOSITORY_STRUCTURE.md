# 📁 Repository Structure

This document outlines the clean, GitHub-ready structure of the Knowledge Document Creation System.

## 🎯 Core Files (Always Include)

### Essential Application Files
- `main.py` - Main Streamlit application
- `requirements.txt` - Python dependencies with versions
- `setup.py` - Environment setup and validation script
- `README.md` - Comprehensive documentation
- `LICENSE` - MIT License
- `.gitignore` - Git ignore rules

### Core Modules
- `Paragraph_extraction_from_pdf.py` - Text extraction module
- `Table_to_text/Detect_table_redact.py` - Table detection and extraction
- `Flowchart_to_text/Detect_flowchart_redact.py` - Flowchart analysis
- `Flowchart_to_text/flowchart_to_text.py` - Ollama integration for vision

## 🚫 Excluded Files (Git Ignored)

### Virtual Environment
- `myenv/` - Python virtual environment (excluded)
- `venv/` - Alternative virtual environment name (excluded)

### Generated Outputs
- `*.pdf` - Generated PDF files
- `*.docx` - Generated Word documents
- `*.txt` - Generated text files
- `*.csv` - Generated CSV files
- `*.xlsx` - Generated Excel files

### Dataset Directories
- `gemini_dataset/` - Large dataset files (excluded)
- `sony_dataset/` - Large dataset files (excluded)
- `Inputs/` - Input files (excluded)
- `ref_pdf_files/` - Reference files (excluded)
- `main_pdf_files/` - Main files (excluded)
- `output/` - Output files (excluded)

### Generated Directories
- `csv/` - Generated CSV directory (excluded)
- `Table_to_text/tables/` - Generated tables (excluded)
- `Table_to_text/tables_data/` - Generated table data (excluded)
- `Flowchart_to_text/all_images/` - Extracted images (excluded)

### Cache and Temporary Files
- `__pycache__/` - Python cache directories
- `*.pyc` - Compiled Python files
- `.DS_Store` - macOS system files
- `*.log` - Log files
- `*.tmp` - Temporary files

## 📋 Clean Repository Structure

```
knowledge-document-creation/
├── README.md                          # 📖 Main documentation
├── LICENSE                            # ⚖️ MIT License
├── requirements.txt                   # 📦 Dependencies
├── setup.py                          # 🔧 Setup script
├── .gitignore                        # 🚫 Git ignore rules
├── main.py                           # 🚀 Main application
├── Paragraph_extraction_from_pdf.py  # 📄 Text extraction
├── Table_to_text/                    # 📊 Table processing
│   └── Detect_table_redact.py
└── Flowchart_to_text/                # 🎨 Flowchart analysis
    ├── flowchart_to_text.py
    └── Detect_flowchart_redact.py
```

## 🚀 Getting Started

1. **Clone the repository**
2. **Create virtual environment**: `python -m venv venv`
3. **Activate environment**: `source venv/bin/activate`
4. **Install dependencies**: `pip install -r requirements.txt`
5. **Run setup**: `python setup.py`
6. **Start application**: `streamlit run main.py`

## 📊 Repository Statistics

- **Total Files**: ~8 core files
- **Lines of Code**: ~1000+ lines
- **Dependencies**: 15+ Python packages
- **Size**: < 1MB (excluding virtual environment)

## 🎯 Benefits of Clean Structure

- ✅ **Reproducible**: Anyone can clone and run
- ✅ **Professional**: Clean, organized structure
- ✅ **Maintainable**: Clear separation of concerns
- ✅ **Scalable**: Easy to add new features
- ✅ **Documented**: Comprehensive README and setup
- ✅ **Licensed**: Proper MIT license

This structure ensures the repository is GitHub-ready, professional, and easily reproducible by other developers.
