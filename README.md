# Delimiter in # Splitter

A lightweight, purposeful desktop utility, designed to bridge the gap between “messy data” and “useful lists”. 

## The Philosophy
Data rarely comes to us exactly the way we want it. A database export, a log file snippet or a raw CSV string, the **Delimiter Splitter** was born out of one simple need: **to uncomplicate the cluttered.**** It is based on the *KISS (Keep It Simple, Stupid)* principle, doing one thing very well, with none of the bloat of complex spreadsheet software.

## Features ## Features
*   **Smarter Splitting:** Quickly split long strings by any custom delimiter (commas, pipes, or tabs or symbols).
*   **Automatic Sanitization:** Strips whitespace so your results are nice and uniform, ready for use right away.
**Workflow-Ready:** Copy your results easily to your next spreadsheet, email, or code block with built-in “Copy Results” feature.
*   **Simple GUI:** A minimalistic, no-frills GUI written in Python's Tkinter optimized for speed and ease of use.

##  Technical Artistry
The application is powered by a clean implementation of **Python 3.12+** and uses **Tkinter** for a native desktop feel. The code is written for readability and maintainability so that the tool can be as reliable as it is simple.

## Getting Started

### Requirements
- Python 3.12 or higher**

### Installing
1.  **Clone the repo**:**
    ```bash
    git clone <repository-url>
    cd "Delimiter Splitter"
    ```
2. **(Optional) Create a virtual environment:**
    ```bash
    python -m venv .venv
    # On Windows:
    .venv\Scripts\activate
    # On macOS/Linux:
    source .venv/bin/activate
    ```

### How to use
Run the application directly with Python:
```bash
python "Delimiter Splitter.py"
```

1.  **Enter your Delimiter:** Type in the character that separates your data (for example, `,`, `;`, `|`).
2.  **Enter your Values:** Paste your raw string into the "Enter values" field.
3. **Split:** Click on "Split" and your data will be displayed in an orderly list.
4.  **Copy:** To get the newline-separated list for your next task, click "Copy Results".

## Example of Use Case
Let’s say you have a list of 200 IDs separated by semicolons. Instead of editing them into a column by hand, you just:
1.  **Paste** your raw string.
2.  **Specify** your delimiter (`;`).
3.  **Copy** & **Split**.

This is not just a splitter. This is a productivity multiplier that honors your time.

---

*Designed with simplicity and efficiency in mind.