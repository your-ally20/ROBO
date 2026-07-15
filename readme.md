 # Windows Voice Interpreter Robot 🤖🎤

A lightweight Python command-line utility that uses the Windows native SAPI (Speech API) to convert typed text into spoken words in real-time.

---

## 🚀 Features
* **Native Windows Integration:** Uses the built-in Microsoft SAPI voice engine (no internet connection required!).
* **Interactive Loop:** Keeps prompting you for text until you decide to exit.
* **Easy Exit:** Just type `quit` to end the session.

---

## 🛠️ Prerequisites

Since this project uses the `win32com.client` library to interface with Windows SAPI, **it is built exclusively for Windows operating systems.**

You will need:
* **Python 3.x** installed.
* The **`pywin32`** library (which provides the `win32com` modules).

---

## 📥 Installation & Setup

1. **Clone or download this repository** to your local machine:
   ```bash
   git clone <your-repository-url>
   cd <your-repository-folder>
   