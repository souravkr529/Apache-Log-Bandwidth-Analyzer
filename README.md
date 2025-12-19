# 📊 Apache Log Bandwidth Analyzer

> **Analyze Apache/Nginx access logs and get detailed per-URL bandwidth reports**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)]()

A lightweight Python tool that parses Apache/Nginx access logs (combined format) and generates detailed bandwidth usage reports. Perfect for identifying bandwidth-heavy URLs and optimizing server costs.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📁 **Multi-file Support** | Auto-discovers and processes multiple log files |
| 🗜️ **Gzip Support** | Handles both plain text and `.gz` compressed logs |
| 📈 **Per-URL Stats** | Detailed breakdown by URL with request counts |
| 💾 **CSV Export** | Exports ranked results to CSV for further analysis |
| 🔢 **AWS-style MB** | Uses decimal MB (1 MB = 1,000,000 bytes) |
| ⚡ **Zero Dependencies** | Uses only Python standard library |

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8+

### Installation

```bash
# Clone the repository
git clone https://github.com/souravkr529/Apache-Log-Bandwidth-Analyzer.git
cd Apache-Log-Bandwidth-Analyzer
```

### Usage

1. **Copy the script** to your Apache/Nginx log directory
2. **Run the analyzer:**

```bash
python ap_access.py
```

3. **View results** in `apache_urls_all_mb.csv`

---

## 📋 Supported Log Formats

The analyzer works with **Apache/Nginx combined log format**:

```
127.0.0.1 - - [10/Dec/2024:10:00:00 +0000] "GET /api/users HTTP/1.1" 200 1234 "https://example.com" "Mozilla/5.0..."
```

### Supported File Extensions

| Pattern | Description |
|---------|-------------|
| `access.txt` | Plain text access logs |
| `access.log` | Standard Apache log files |
| `access.log.*` | Rotated log files |
| `*.log` | Any log file |
| `*.gz` | Gzip compressed logs |

---

## 📊 Output Format

The script generates a CSV file (`apache_urls_all_mb.csv`) with:

| Column | Description |
|--------|-------------|
| `rank` | Rank by bandwidth usage |
| `url` | Request URL path |
| `requests` | Number of requests |
| `mb` | Bandwidth in MB (decimal) |
| `percent_of_total` | Percentage of total bandwidth |

### Sample Output

```
========================================================================
Apache Bandwidth FULL Report (auto-detect files, ALL URLs -> CSV)
------------------------------------------------------------------------
• access.log
• access.log.1.gz
------------------------------------------------------------------------
Total requests              : 125,432
Total unique URLs           : 3,847
Total egress (body bytes)   : 2,345.67 MB (decimal)
------------------------------------------------------------------------
ALL URLs CSV saved: apache_urls_all_mb.csv
```

---

## ⚙️ Configuration

Edit the settings at the top of the script:

```python
# Include query strings in URL keys
INCLUDE_QUERY = False  # Set True to include ?query-string

# Log file patterns to search
LOG_GLOBS = [
    "access.txt", "access.log", "access.log.*",
    "*.log", "*.txt", "*.gz"
]

# Output filename
CSV_NAME = "apache_urls_all_mb.csv"

# MB calculation (AWS-style decimal)
MB_DIVISOR = 1_000_000
```

---

## 🧠 How It Works

```mermaid
flowchart TD
    A[Start] --> B[Find Log Files]
    B --> C{Files Found?}
    C -->|No| D[Show Warning]
    C -->|Yes| E[Parse Each File]
    E --> F[Extract URL & Bytes]
    F --> G[Aggregate by URL]
    G --> H[Sort by Bandwidth]
    H --> I[Export to CSV]
    I --> J[Print Summary]
```

---

## 📁 Project Structure

```
Apache-Log-Bandwidth-Analyzer/
├── ap_access.py      # Main analyzer script
├── README.md         # Documentation
├── LICENSE           # MIT License
└── .gitignore        # Git ignore file
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## ⭐ Show Your Support

Give a ⭐ if this project helped you!

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/souravkr529">Sourav Kumar</a>
</p>
