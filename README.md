# 🛡️ AI-Powered Phishing Detection System

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![Security](https://img.shields.io/badge/Security-Cybersecurity-red?style=for-the-badge&logo=shield)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Level](https://img.shields.io/badge/Level-Master's%20Research-purple?style=for-the-badge)
![Tests](https://img.shields.io/badge/Tests-Passing-brightgreen?style=for-the-badge)

> A multi-layered, AI-powered phishing detection tool combining heuristic URL analysis, email header inspection, entropy scoring, and brand impersonation detection — built for cybersecurity research and educational use.

---

## 📸 Demo

```
 ██████╗ ██╗  ██╗██╗███████╗██╗  ██╗    ██████╗ ███████╗████████╗███████╗ ██████╗████████╗
 ██╔══██╗██║  ██║██║██╔════╝██║  ██║    ██╔══██╗██╔════╝╚══██╔══╝██╔════╝██╔════╝╚══██╔══╝
...

════════════════════════════════════════════════════════════════════════
  ANALYSIS RESULT — URL
════════════════════════════════════════════════════════════════════════

  Target:   http://paypal-account-verify.tk/login?confirm=true
  Hash:     a3f9c2d1...

  Risk Score:  87.5/100  [████████████████████████████████░░░░░░░░]
  Risk Level:  🔴 CRITICAL
  Confidence:  96.0%

  THREAT INDICATORS DETECTED
  ⚠  Suspicious TLD: .tk (+20)
  ⚠  Brand name used in subdomain (impersonation) (+30)
  ⚠  No HTTPS encryption (+10)
  ⚠  Multiple suspicious keywords (3) (+15)
  ⚠  Unusually long URL (52 chars) (+15)

  🚨 PHISHING DETECTED — DO NOT CLICK / OPEN THIS
```

---

## 🚀 Features

| Feature | Description |
|---|---|
| 🔗 **URL Analysis** | Domain entropy, TLD scoring, brand impersonation, IP detection |
| 📧 **Email Analysis** | Header parsing, sender spoofing, urgent language detection |
| 🤖 **AI Scoring Engine** | Weighted multi-feature risk scoring (0-100) |
| 📦 **Batch Scanning** | Analyze hundreds of URLs from a file |
| 💾 **JSON Reports** | SHA-256 hashed forensic reports for each scan |
| 🎨 **Rich CLI** | Colour-coded terminal interface with live progress |
| 🧪 **Full Test Suite** | 20+ unit tests with pytest |

---

## 🔬 How It Works

This tool implements a **5-stage detection pipeline**:

```
Input URL/Email
      │
      ▼
[1] Feature Extraction
    ├── URL parsing (domain, TLD, path, subdomain depth)
    ├── Entropy calculation (detects randomized domains)
    ├── Keyword scanning (paypal, verify, urgent, etc.)
    └── Brand impersonation check

      │
      ▼
[2] Heuristic Scoring Engine
    ├── 15+ weighted risk rules
    ├── Score range: 0-100
    └── Confidence estimation

      │
      ▼
[3] Risk Classification
    ├── LOW      (0-24)
    ├── MEDIUM   (25-49)
    ├── HIGH     (50-74)
    └── CRITICAL (75-100)

      │
      ▼
[4] Indicator Reporting
    └── Human-readable explanation of each threat signal

      │
      ▼
[5] JSON Report Generation
    └── SHA-256 hashed, timestamped forensic output
```

### Risk Scoring Rules

| Indicator | Weight |
|---|---|
| IP address as domain | +25 |
| Brand name in subdomain | +30 |
| Suspicious TLD (.tk, .ml, .xyz…) | +20 |
| @ symbol in URL | +20 |
| Spoofed sender (email) | +35 |
| URL shortener detected | +15 |
| High domain entropy | +12 |
| No HTTPS | +10 |
| URL length > 100 chars | +15 |
| Urgent language (email) | +25 |

---

## 🛠️ Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/phishing-detector.git
cd phishing-detector

# Install dependencies
pip install -r requirements.txt

# Run the tool
python main.py
```

**Requirements:** Python 3.10+, colorama, pytest

---

## 📖 Usage

### Interactive Mode (Recommended)
```bash
python main.py
```

### Analyze a Single URL
```bash
python main.py --url "http://paypal-verify.tk/login"
```

### JSON Output (for scripting/integration)
```bash
python main.py --url "http://suspicious-site.tk" --json
```

### Batch Scan (file with one URL per line)
```bash
python main.py --batch data/sample_urls.txt
```

### Run Demo Samples
```bash
python main.py --demo
```

### Analyze an Email (Interactive Mode → Option 2)
Paste full email including headers:
```
From: security@paypa1-alert.com
Subject: URGENT: Verify your account now!

Your account will be suspended. Click: http://phish.tk/login
END
```

---

## 🧪 Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ -v --tb=short
```

**Test Coverage:**
- URL feature extraction (10 tests)
- Email analysis (5 tests)
- Feature extractor internals (5 tests)
- Result structure & bounds (4 tests)

---

## 📁 Project Structure

```
phishing-detector/
├── main.py                  # CLI entry point
├── src/
│   └── detector.py          # Core detection engine
├── tests/
│   └── test_detector.py     # Full test suite
├── data/
│   └── sample_urls.txt      # Sample URLs for batch testing
├── reports/                 # Auto-generated JSON reports
├── requirements.txt
└── README.md
```

---

## 🔭 Future Enhancements

- [ ] Train a proper ML model (Random Forest / XGBoost) on PhishTank dataset
- [ ] WHOIS domain age lookup via API
- [ ] VirusTotal API integration
- [ ] Real-time browser extension (Chrome/Firefox)
- [ ] Web dashboard (Flask/FastAPI)
- [ ] BERT-based email body classifier
- [ ] MITRE ATT&CK T1566 technique mapping

---

## 📚 Research References

- APWG eCrime Research Dataset
- PhishTank Open Community Dataset
- MITRE ATT&CK: Phishing (T1566)
- ISCX URL 2016 Dataset
- "Phishing Detection Using Machine Learning Techniques" — IEEE 2020

---

## ⚠️ Disclaimer

> This tool is developed **strictly for educational and authorized cybersecurity research purposes**.
> Do NOT use this tool on systems or URLs without explicit authorization.
> The author takes no responsibility for misuse of this software.
> This project was created as part of a Master's-level Cybersecurity research portfolio.

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

## 👤 Author

**Master's Student — Cybersecurity**
Building a GitHub portfolio | LinkedIn: [Your Profile]

*"Security is not a product, but a process." — Bruce Schneier*
