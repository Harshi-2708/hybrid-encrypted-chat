# hybrid-encrypted-chat
A hybrid encrypted chat system using AES-CFB and Isolation Forest phishing detection
# 🔐 Hybrid Encrypted Chat with Isolation Forest Phishing Detection

## 📄 Abstract
Secure communication is critical in today’s digital world. Phishing attacks exploit human trust and bypass traditional defenses.  
This project integrates **AES encryption (CFB mode)** with **Isolation Forest anomaly detection** to provide both confidentiality and phishing protection in a multi‑client chat system.  
A **Streamlit UI** ensures usability and real‑time alerts, making the system both secure and user‑friendly.

---

## 🟦 Introduction
- **Problem:** Rising phishing threats in online communication.  
- **Gap:** Existing chat systems focus only on encryption or only on detection.  
- **Objective:** Build a hybrid system that ensures both **privacy** and **security**.  
- **Approach:**  
  - AES‑CFB encryption for confidentiality.  
  - Isolation Forest for phishing detection.  
  - Multi‑client chat with Streamlit interface.

---

## 🟩 Existing Solutions
- **Encrypted Messaging Apps** (WhatsApp, Signal): Strong encryption, but limited phishing detection.  
- **Phishing Detection Tools** (browser filters, email scanners): Detect phishing, but don’t secure chat communication.  
- **Gap Identified:** No integrated solution combining **real‑time encryption + phishing detection** in a chat system.

---

## 🟨 Literature Review
- **AES Encryption:** Widely recognized standard for secure communication [1].  
- **Isolation Forest:** Effective anomaly detection method for phishing [2].  
- **Hybrid Approaches:** Research shows combining ML with cryptography enhances security [3].  
- **Contribution:** This project builds on these foundations but adds originality with a **multi‑client chat + Streamlit UI**.

---

## ⚙️ Features
- AES‑CFB encryption for secure message transmission.  
- Isolation Forest anomaly detection for phishing prevention.  
- Multi‑client chat system using Python sockets.  
- Streamlit UI with **color‑coded chat bubbles** (green = safe, red = phishing).  
- Real‑time alerts and user‑friendly interface.
