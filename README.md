# 🧠 VOIDNET

> **AI-Powered Password Intelligence System (Terminal-Based Cybersecurity Tool)**

VOIDNET is a high-performance, terminal-based cybersecurity tool built for **ethical password auditing and analysis**.
Unlike traditional brute-force tools, VOIDNET uses **intelligent wordlist generation and behavioral pattern inference** to simulate real-world password attacks.

---

## ⚡ Features

* 🔐 **Multi-threaded Hash Cracking**
  Fast password testing using parallel execution

* 🧠 **AI-Inspired Wordlist Generation**
  Generates smart password candidates based on human behavior patterns

* 🔍 **Automatic Hash Detection**
  Supports:

  * MD5
  * SHA1
  * SHA256

* 📊 **Password Strength Analyzer**

  * Entropy calculation
  * Strength classification (WEAK / MEDIUM / STRONG / VERY STRONG)

* 🖥️ **Terminal-Based CLI**
  Lightweight and optimized for Kali Linux environments

---

## 🧱 Project Structure

```
voidnet/
├── core/
│   ├── cracker.py
│   ├── hash_engine.py
├── ai/
│   ├── wordlist_ai.py
├── utils/
│   ├── entropy.py
│   ├── rules.py
├── cli/
│   └── main.py
├── requirements.txt
└── run.py
```

---

## 🚀 Installation

```bash
git clone https://github.com/yourusername/voidnet.git
cd voidnet
python3 -m venv voidnet-env
source voidnet-env/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

---

## ▶️ Usage

### 1. Create a Hash File

```bash
echo -n "password" | md5sum | awk '{print $1}' > hashes.txt
```

---

### 2. Run VOIDNET

```bash
python run.py --target hashes.txt --mode ai
```

---

### 3. Use Custom Wordlist

```bash
python run.py --target hashes.txt --wordlist wordlist.txt --mode ai
```

---

## 🧪 Example Output

```
[VOIDNET] Initializing...
[VOIDNET] Generating AI wordlist...
[VOIDNET] Testing candidates...

CRACKED: admin@123
Entropy: 48.70
Strength: MEDIUM
```

---

## ⚠️ Disclaimer

VOIDNET is intended **strictly for educational and ethical purposes only**.

* ✅ Authorized penetration testing
* ✅ Bug bounty programs
* ✅ Security research

**Do NOT use this tool on systems you do not own or have explicit permission to test.**

---

## 🧠 Roadmap

* [ ] Real AI model integration (DistilBERT / custom training)
* [ ] Phrase-aware password prediction
* [ ] GPU acceleration
* [ ] Web login testing module
* [ ] CVE/password leak integration
* [ ] Installable CLI (`pip install voidnet`)

---

## 🤝 Contributing

Contributions are welcome!

```bash
git fork
git checkout -b feature-name
git commit -m "Add feature"
git push origin feature-name
```

---

## 📜 License

MIT License

---

## ⚡ Author

**Cybertarr-A**
Cybersecurity Researcher | AI Developer | System Architect

---

> “VOIDNET doesn’t guess passwords. It predicts them.” ⚡
