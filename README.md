# 🔐 AI-Based Smart Security and Cloud System

## 📌 Project Overview

The **AI-Based Smart Security and Cloud System** is a web application built using **Streamlit** that provides advanced cybersecurity features such as user authentication, phishing detection, XSS attack prevention, secure file storage, and a real-time security dashboard.

This system simulates how modern applications protect users and data using intelligent security checks and cloud-based storage techniques.

---

## 🚀 Features

### 🔑 User Authentication

* Secure user registration and login system
* Session-based authentication
* Password protection using hashing

### 🔒 Password Strength Checker

* Evaluates password strength based on:

  * Length
  * Uppercase & lowercase letters
  * Numbers
  * Special characters

### 🌐 Phishing Detection

* Detects suspicious URLs
* Flags unsafe or malicious links
* Logs phishing attempts for analysis

### 💻 XSS Attack Detection

* Identifies malicious scripts in user input
* Prevents execution of harmful code
* Demonstrates real-time protection

### 📁 Secure File Upload

* Detects risky file types (.exe, .bat, etc.)
* Encrypts files before storage
* Stores files securely in local cloud directory

### 📊 Security Dashboard

* Displays uploaded files with size
* Search functionality for files
* File download feature
* Graph visualization of file sizes
* Attack analysis using logs

---

## 🛠️ Technologies Used

* **Python**
* **Streamlit**
* **SQLite3**
* **Pandas**
* **Regular Expressions (re)**
* **OS Module**

---

## 📂 Project Structure

```
project/
│
├── app.py                # Main Streamlit application
├── cyber_cloud.db       # SQLite database
├── files/               # Stored encrypted files
├── README.md            # Project documentation
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2️⃣ Install Dependencies

```bash
pip install streamlit pandas
```

### 3️⃣ Run the Application

```bash
streamlit run app.py
```

---

## 🔐 Security Mechanisms

* Password hashing for secure authentication
* XSS pattern detection using regex
* Phishing URL analysis
* File type risk detection
* Basic encryption for stored files
* Attack logging system for monitoring threats

---

## 📸 Screens Included (Optional)

* Login/Register Page
* Password Checker
* Phishing Detection
* XSS Demo
* File Upload System
* Dashboard with Graphs

---

## 📈 Future Enhancements

* 🤖 AI/ML-based threat detection
* ☁️ Cloud storage integration (AWS, Firebase)
* 🔐 Advanced encryption (AES, RSA)
* 📱 Mobile responsive UI
* 📊 Detailed analytics dashboard

---

## 👩‍💻 Author

**Vaishnavi Dhakane**

---

## 📜 License

This project is for educational purposes and can be modified and reused.

---

## ⭐ Conclusion

This project demonstrates how modern applications can integrate **security + cloud storage + intelligent detection** into a single platform, making it a strong foundation for real-world cybersecurity systems.
