# 🖼️ Ubuntu Image Fetcher

This Python script fetches multiple images from given URLs, saves them into a local folder, and ensures **safe, duplicate-free downloads**.  
It follows the Ubuntu philosophy of **“I am because we are”** by encouraging responsible sharing and community respect.

---

## ✨ Features
- ✅ Fetch multiple images at once.  
- ✅ Automatically creates a folder `Fetched_Images` to store images.  
- ✅ Prevents duplicate downloads by using MD5 hash checks.  
- ✅ Validates that downloaded content is an actual image via HTTP headers.  
- ✅ Generates a timestamped filename if no valid filename exists in the URL.  
- ✅ Handles network issues with error reporting.  

---

## 📦 Requirements
- Python 3.7+  
- Install dependencies:
  ```bash
  pip install requests
