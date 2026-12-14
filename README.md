# 🌐 Webpage Title Scraper | Python Automation

A Python-based web scraping tool that automatically extracts webpage titles from user-provided URLs and saves the results into a text file.

Developed as **Task 3** of the CodeAlpha Python Programming Internship.

## 🚀 Project Overview

Manually opening websites and copying their page titles can be repetitive.

This project automates that process using Python. Users enter a website URL, and the program fetches its HTML content, extracts the webpage title, and saves the result in a text file.

The application is designed to demonstrate practical Python automation, HTTP requests, regular expressions, and file handling.

## ✨ Features

- **Dynamic URL Input:** Accepts website URLs from users at runtime.
- **Automated Web Scraping:** Retrieves webpage HTML using HTTP requests.
- **Title Extraction:** Extracts page titles using Python regular expressions.
- **Automatic File Saving:** Saves the extracted title and website URL into a text file.
- **URL Validation:** Checks basic URL formatting before making requests.
- **Error Handling:** Handles connection failures, request timeouts, HTTP errors, and file errors.
- **Simple Execution:** Runs directly from the terminal without requiring a web framework.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Requests | Fetches webpage HTML content |
| Regular Expressions (re) | Extracts webpage titles |
| OS | Handles file paths |
| File Handling | Saves extracted information |
| Exception Handling | Manages runtime errors |

## 📂 Project Structure

```text
CodeAlpha_TaskAutomation/
│
├── 3.py
├── requirements.txt
├── page_title.txt
└── README.md
```

| File | Description |
|---|---|
| `3.py` | Main Python application |
| `requirements.txt` | Required Python dependency |
| `page_title.txt` | Stores extracted webpage information |
| `README.md` | Project documentation |

`page_title.txt` is generated when the program successfully extracts a title.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Beebijan-cse/CodeAlpha_TaskAutomation.git
```

### 2. Navigate to the project folder

```bash
cd CodeAlpha_TaskAutomation
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python 3.py
```

## 💻 How It Works

The application follows a simple workflow:

```text
       User Enters URL
              |
              v
       URL Validation
              |
              v
       Send HTTP Request
              |
              v
       Receive HTML Content
              |
              v
       Extract <title> Tag
              |
              v
       Save Result to TXT
              |
              v
       Display Success Message
```

## 📸 Example Execution

**Input:**

```text
Enter website URL: https://github.com
```

**Terminal Output:**

```text
Fetching webpage...

Title extracted successfully!

Webpage Title: GitHub: Let's build from here
Website URL: https://github.com

Saved to: page_title.txt
```

*Note: The actual extracted title may vary depending on the webpage.*

**Generated File: `page_title.txt`**

```text
Webpage Title: GitHub: Let's build from here
Website URL: https://github.com
```

## 🧠 Python Concepts Demonstrated

Through this project, I applied:

- HTTP requests and response handling.
- HTML content retrieval.
- Regular expressions for text extraction.
- URL parsing and basic input validation.
- File creation and writing.
- Exception handling.
- Python standard library modules.

## ⚠️ Limitations

- Extracts webpage titles rather than complete webpage content.
- Requires an internet connection.
- Some websites may block automated requests.
- Websites that generate their titles dynamically using JavaScript may not return the final title in the initial HTML response.
- The output file is overwritten with the latest successful result.

## 🔮 Future Improvements

- Add a graphical user interface.
- Support extracting titles from multiple URLs.
- Store historical results in CSV format.
- Add a scraping history feature.
- Improve HTML parsing and title extraction.

## 🎯 Learning Outcomes

This project strengthened my practical understanding of Python automation and web scraping.

It helped me understand how Python communicates with websites, retrieves HTML content, extracts specific information, and stores results using file handling.

## 👩‍💻 Author

**A. Beebijan**

B.Tech Computer Science and Engineering Student

**GitHub:** Beebijan-cse

**Project:** CodeAlpha Python Programming Internship – Task 3
