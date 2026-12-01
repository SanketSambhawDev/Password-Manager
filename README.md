# 🔐 PYTHON PASSWORD MANAGER

**Secure. Simple. Yours.**

A Python-powered CLI application to protect, store, and manage your credentials.

![Password Manager Animation](./assets/Neon%20Password%20Manager%20UI%20Animation.gif)

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Encryption](https://img.shields.io/badge/Encryption-Fernet-brightgreen)
![Storage](https://img.shields.io/badge/Storage-JSON-orange)
![Interface](https://img.shields.io/badge/Interface-CLI-black)
![Status](https://img.shields.io/badge/Status-Completed-success)

---

## ⚡ ABOUT THE PROJECT

**Password Manager** is a command-line application developed using Python to securely manage website credentials.

It uses master password protection, key derivation, and Fernet encryption to protect stored credential records.

The project focuses on applying Python fundamentals to a practical application while exploring modular programming and basic security concepts.

## 🚀 FEATURES

| Feature | Description |
| :--- | :--- |
| 🔑 Master Password | Create and unlock your personal vault |
| 🔒 Encrypted Storage | Encrypt credential records using Fernet |
| ➕ Add Credentials | Save website, username, and password |
| 👁️ View Credentials | Access stored account information |
| 🔍 Search Credentials | Find saved credentials |
| ✏️ Update Credentials | Modify existing records |
| 🗑️ Delete Credentials | Remove stored records |
| ⚡ Password Generator | Generate strong random passwords |
| 🔄 Change Master Password | Change password and re-encrypt records |
| 🔐 Lock Vault | Lock the vault when finished |

## 🧠 TECHNOLOGIES USED

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![JSON](https://img.shields.io/badge/JSON-000000?style=for-the-badge&logo=json&logoColor=white)
![Cryptography](https://img.shields.io/badge/Cryptography-Security-green?style=for-the-badge)
![GitHub](https://img.shields.io/badge/Git-GitHub-orange?style=for-the-badge&logo=github&logoColor=white)

- **Python** – Application logic and modular structure
- **Fernet** – Symmetric encryption
- **PBKDF2-HMAC** – Password-based key derivation using SHA-256
- **JSON** – Configuration and data serialization
- **getpass** – Hidden password input

## 📂 PROJECT STRUCTURE

```text
Password-Manager/
│
├── assets/
│   └── Neon Password Manager UI Animation.gif
│
├── data/
│   └── Generated locally at runtime
│
├── menu.py
├── security.py
├── storage.py
├── vault.py
├── .gitignore
└── README.md
```

## ⚙️ INSTALLATION & SETUP

### 1. Clone the repository

```bash
git clone https://github.com/SanketSambhawDev/Password-Manager.git
```

### 2. Navigate to the project directory

```bash
cd Password-Manager
```

### 3. Install the required dependency

```bash
py -m pip install cryptography
```

### 4. Run the application

```bash
py menu.py
```

### 5. Create your master password

On the first run, create and confirm your master password. Then unlock your vault to start managing credentials.

## 🔐 SECURITY IMPLEMENTATION

- Fernet symmetric encryption protects stored credential records.
- PBKDF2-HMAC with SHA-256 derives an encryption key from the master password and a random salt.
- Random salts are generated during master password creation.
- `getpass` hides password input in the terminal.
- Changing the master password re-encrypts existing credential records using the new key.
- The `data/` directory is excluded from Git version control.

## 🎯 WHAT I LEARNED

Building this project helped me practice:

- Working with Python modules and imports.
- Reading and writing JSON files.
- Handling exceptions and file operations.
- Using external Python libraries.
- Implementing encryption and password-based key derivation.
- Organizing a multi-file Python application.
- Managing sensitive files using `.gitignore`.
- Building a complete command-line project.

## ⚠️ DISCLAIMER

This project is developed for educational purposes. It has not undergone a professional
