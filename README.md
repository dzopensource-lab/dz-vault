# 🔐 DZ Vault

**Secure Offline Password Manager** · **Gestionnaire de mots de passe hors-ligne**

[![Version](https://img.shields.io/badge/version-1.0.0-d4af37?style=for-the-badge)](https://github.com/dzopensource-lab/dz-vault/releases)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Windows-lightgrey?style=for-the-badge&logo=windows)](https://github.com/dzopensource-lab/dz-vault/releases)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=for-the-badge)](https://github.com/dzopensource-lab/dz-vault/pulls)

**DZ Vault** is a **100% offline**, **encrypted**, and **multilingual** password manager for Windows. It stores all your credentials locally using strong **Fernet encryption (AES-128 + HMAC-SHA256)** — no cloud, no telemetry, no account required.

---

## ✨ Features

- 🔒 **Military-grade encryption** — Fernet (AES-128 in CBC mode + HMAC-SHA256)
- 🖥️ **100% offline** — no network, no cloud, no tracking
- 🌍 **Multilingual UI** — French, English, Arabic
- 🎲 **Strong password generator** — 16-char with symbols
- 🛡️ **Master password verification** — via encrypted token, never stored in plaintext
- 📦 **Portable** — single `.exe`, no installation needed
- 💾 **Local SQLite database** — `dz_vault.db` stays on your machine
- 🎨 **Modern dark UI** — built with Tkinter, gold accents
- 🔐 **Secure clipboard** — copy passwords to clipboard with one click
- 🗑️ **Easy deletion** — remove entries with confirmation

---

## 📸 Screenshots

> _Coming soon — add your screenshots here by dragging and dropping images._

---

## 🚀 Installation

### Option 1 — Pre-built EXE (Windows, recommended)

1. Download `DZ-Vault.exe` from [Releases](https://github.com/dzopensource-lab/dz-vault/releases)
2. Double-click to run — no installation required
3. The database `dz_vault.db` is created automatically in the same folder
4. Keep both files (`DZ-Vault.exe` + `dz_vault.db`) together

### Option 2 — From source (developers)

```bash
git clone https://github.com/dzopensource-lab/dz-vault.git
cd dz-vault
pip install -r requirements.txt
python vault.py
