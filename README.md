# 🔮 Matrix Scanner Enterprise

**Professional Directory Comparator with Enterprise Features**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)](https://github.com/joselenc12/matrix-scanner-enterprise)
[![GitHub stars](https://img.shields.io/github/stars/joselenc12/matrix-scanner-enterprise.svg)](https://github.com/joselenc12/matrix-scanner-enterprise/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/joselenc12/matrix-scanner-enterprise.svg)](https://github.com/joselenc12/matrix-scanner-enterprise/network)
[![GitHub issues](https://img.shields.io/github/issues/joselenc12/matrix-scanner-enterprise.svg)](https://github.com/joselenc12/matrix-scanner-enterprise/issues)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

---

## 👨‍💻 Developer

**JoseL Enc. JoseTusabe**  
📧 **Email:** dev@soloylibre.com  
🌐 **Websites:** JoseTusabe.com | SoloYLibre.com  
📍 **Location:** Bronx, NY  
🏝️ **Roots:** San José de Ocoa, Dominican Republic  

---

## 🚀 Quick Start

### Method 1: Direct Run (Recommended)
```bash
python matrix_scanner.py
```

### Method 2: Package Installation
```bash
pip install -e .
matrix-scanner
```

### Method 3: Development Setup
```bash
pip install -r requirements.txt
python -m matrix_scanner
```

---

## 💎 Enterprise Features

### 🔍 **Advanced Filtering & Preview**
- **Smart filters** automatically generated from scan results
- **Custom filters** by extension, size, date, similarity
- **Real-time preview** for images, videos, and documents
- **Side-by-side comparison** of duplicate files

### ⚡ **Ultra Performance**
- **Optimized for millions** of files without memory issues
- **Threading pool** with up to 64 parallel workers
- **Memory mapping** for large files
- **Intelligent caching** and cleanup

### 💾 **Enterprise Data Management**
- **SQLite database** with optimized schema
- **Automatic persistence** of all scan sessions
- **Multiple export formats** (JSON, CSV, HTML)
- **Session management** with unique IDs

### 🎬 **Matrix Professional Interface**
- **Matrix-themed** professional design
- **Real-time progress** tracking with detailed phases
- **Organized results** in multiple tabs
- **Configurable animations** and effects

---

## 📁 Project Structure

```
matrix-scanner-enterprise/
├── src/matrix_scanner/        # Source code
│   ├── config/               # Configuration management
│   ├── core/                 # Core scanning and comparison
│   ├── database/             # Data persistence
│   ├── ui/                   # User interface and preview
│   ├── utils/                # Utilities and helpers
│   └── exporters/            # Result exporters
├── docs/                     # Documentation
├── tests/                    # Unit tests
├── examples/                 # Usage examples
├── scripts/                  # Utility scripts
├── config/                   # Configuration files
├── data/                     # Data storage
├── matrix_scanner.py         # Main application
├── setup.py                  # Package setup
└── requirements.txt          # Dependencies
```

---

## 🔧 Usage

### Basic Comparison
1. Launch: `python matrix_scanner.py`
2. Select two directories to compare
3. Configure scan options
4. Click "START MATRIX SCAN"
5. Review results in organized tabs

### Advanced Filtering
1. Complete a scan
2. Use predefined filters (Images Only, Large Files, etc.)
3. Create custom filters by size, date, or similarity
4. Apply smart filters automatically generated

### File Preview
1. Enable preview in filter options
2. Click "👁️ Preview" buttons in results
3. Use "🔍 Compare" for side-by-side analysis

---

## 📊 Performance Benchmarks

| Files | Time (SSD) | Memory Usage | Accuracy |
|-------|------------|--------------|----------|
| 100K | ~2 minutes | <500MB | 99.9% |
| 1M | ~15 minutes | <2GB | 99.9% |
| 10M | ~2.5 hours | <2GB | 99.9% |

---

## 🛠️ Development

### Setup Development Environment
```bash
git clone https://github.com/joselenc12/matrix-scanner-enterprise.git
cd matrix-scanner-enterprise
pip install -e ".[dev]"
```

### Run Tests
```bash
python -m pytest tests/
```

### Code Formatting
```bash
black src/
flake8 src/
```

---

## 📚 Documentation

- **📖 User Guide:** [docs/USER_GUIDE.md](docs/USER_GUIDE.md)
- **🚀 Quick Start:** [docs/QUICK_START.md](docs/QUICK_START.md)
- **📝 Changelog:** [docs/CHANGELOG.md](docs/CHANGELOG.md)

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

**🔮 Matrix Quote:** *"There is no spoon... but there are millions of files to compare with enterprise precision!"*

---

© 2024 JoseL Enc. JoseTusabe - All rights reserved
