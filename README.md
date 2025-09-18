<div align="center">

# 💰 Expense Tracker (CLI)

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg?style=for-the-badge)

A robust command-line expense management system to track, analyze, and manage your financial data with persistent CSV storage.

</div>

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📝 **Add Expense** | Record expenses with date, category, description, and amount |
| 📊 **View All** | Display expenses in a clean, tabular format |
| 🔍 **Smart Search** | Find expenses by category or date with precision |
| 📈 **Total Summary** | Calculate and display total expense amounts |
| 🗑️ **Delete Records** | Remove expenses by ID or index |
| 💾 **Persistent Storage** | Automatic CSV file management with data integrity |

---

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3.8+-3776ab?style=flat-square&logo=python&logoColor=white)
![CSV](https://img.shields.io/badge/Storage-CSV-1f77b4?style=flat-square)
![CLI](https://img.shields.io/badge/Interface-Command%20Line-000000?style=flat-square)
![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-green?style=flat-square)

---

## 🚀 Getting Started

### 📋 Prerequisites
- Python 3.8 or higher
- Git (optional, for cloning)

### ⚙️ Installation

1. **Clone the repository**
```bash
git clone https://github.com/sunbyte16/expense-tracker-cli.git
cd expense-tracker-cli
```

2. **Create virtual environment (recommended)**
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

### 🎯 Quick Start

| Platform | Command |
|----------|---------|
| 🪟 **Windows** | `run.bat` or `python expense_tracker.py` |
| 🍎 **macOS/Linux** | `./run.sh` or `python3 expense_tracker.py` |

> 📁 The `expenses.csv` file will be created automatically on first run.

---

## 🧭 Usage Guide

### 📱 Menu Navigation
| Option | Action |
|--------|--------|
| 1️⃣ | Add new expense |
| 2️⃣ | View all expenses |
| 3️⃣ | Search expenses |
| 4️⃣ | View total expenses |
| 5️⃣ | Delete an expense |
| 6️⃣ | Exit application |

### 📝 Input Requirements
- 📅 **Date Format**: `YYYY-MM-DD` (e.g., 2024-01-15)
- 💰 **Amount**: Non-negative decimal number (e.g., 25.50)
- 🏷️ **Category**: Case-insensitive exact match for search

---

## 📂 Project Structure

```
expense-tracker-cli/
├── 📄 expense_tracker.py     # Main application file
├── 📊 expenses.csv           # Data storage (auto-created)
├── 📋 requirements.txt       # Dependencies list
├── 🚫 .gitignore            # Git ignore rules
├── 🪟 run.bat               # Windows runner
├── 🐧 run.sh                # Unix/Linux runner
└── 📖 README.md             # Documentation
```

### 📊 Data Schema
```csv
id,date,category,description,amount
1,2024-01-15,Groceries,Weekly shopping,85.50
2,2024-01-16,Transport,Gas for car,45.00
```

---

## 🔧 Technical Details

### ⚡ Key Features
- 🔄 **Immediate Persistence**: Each expense is saved instantly
- 🛡️ **Error Handling**: Graceful handling of invalid inputs and file operations
- 🔍 **Smart Search**: Case-insensitive category matching and exact date search
- 📈 **Data Integrity**: Automatic CSV header management and data validation

### 🏗️ Architecture
- **Modular Design**: Separate functions for each operation
- **CSV Storage**: Simple, portable data format
- **Input Validation**: Robust error checking and user feedback

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 🔗 Connect With Me

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/sunbyte16)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/sunil-kumar-bb88bb31a/)
[![Portfolio](https://img.shields.io/badge/Portfolio-FF5722?style=for-the-badge&logo=todoist&logoColor=white)](https://lively-dodol-cc397c.netlify.app)

</div>

---

<div align="center">

### 💝 Created By **Sunil Sharma**

![Made with Love](https://img.shields.io/badge/This%20is%20Crafted%20By%20Sharmaji-❤️-red.svg?style=for-the-badge)

**⭐ Star this repository if you found it helpful!**

</div>

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<div align="center">

![Visitor Count](https://img.shields.io/badge/Visitors-Thank%20You!-blue.svg?style=for-the-badge)

</div>

