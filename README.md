# 🔍 PDF Comparison & Patching Tool

Welcome! This is a simple yet powerful web application built with Python and Flask that lets you compare two PDF documents side-by-side, highlight visual differences, and selectively merge/patch changes from one PDF to another.

Whether you're comparing document revisions, checking layout updates, or needing to cherry-pick edits from a newer PDF draft back into an older one, this tool does the heavy lifting for you visually.

---

## ✨ Features

- **Automated Page Matching**: Uses Structural Similarity Index Measure (SSIM) to match corresponding pages between two PDFs automatically (meaning it works even if pages are in a different order or inserted/deleted!).
- **Visual Diff Highlighting**: Highlights differences between matched pages using OpenCV and draws bounding boxes around any detected changes.
- **Interactive Patching**: Click on highlighted changes in the user interface to accept or reject them, seamlessly patching sections from the revised document onto your baseline page.
- **PDF Compilation**: Once all revisions are settled, compile the modified pages back into a single final PDF document.

---

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **Computer Vision & Image Processing**: OpenCV (`opencv-contrib-python`), scikit-image (`skimage`), Pillow (`PIL`), and imutils
- **PDF Conversion & Generation**: `pdf2jpg`, `fpdf`
- **Frontend**: HTML5, CSS3, jQuery, and Bootstrap

---

## 🚀 Getting Started

### 📋 Prerequisites

Before running the application, make sure you have:
1. **Python 3.x** installed on your machine.
2. **Java Runtime Environment (JRE)** installed and added to your system path. This is required by the `pdf2jpg` library to convert PDF pages into images.

---

### 💻 Step-by-Step Installation

Follow these quick steps to get the project running locally:

#### 1. Clone the repository
```bash
git clone https://github.com/EshwarRam22/pdf-comparision-tool.git
cd pdf-comparision-tool
```

#### 2. Create a Virtual Environment (Recommended)
Set up a clean environment for your dependencies:
```bash
# Windows
python -m venv env
env\Scripts\activate

# macOS / Linux
python3 -m venv env
source env/bin/activate
```

#### 3. Install Dependencies
Install Flask, OpenCV, scikit-image, and the rest of the libraries:
```bash
pip install flask opencv-contrib-python scikit-image imutils pdf2jpg fpdf pillow
```

#### 4. Run the Application
Start the Flask development server:

**For Windows (PowerShell):**
```powershell
$env:FLASK_APP="pdf_comparision.py"
flask run
```

**For Windows (Command Prompt):**
```cmd
set FLASK_APP=pdf_comparision.py
flask run
```

**For macOS / Linux:**
```bash
export FLASK_APP=pdf_comparision.py
flask run
```

Once started, open your browser and head over to **http://127.0.0.1:5000** to begin comparing!

---

## 📂 Project Structure

```text
├── pdf_comparision.py      # Main Flask backend logic
├── templates/              # HTML layout templates
│   └── pdf_comparision.html
├── static/                 # Static assets & runtime-generated files
│   ├── img/                # Extracted images from PDFs
│   ├── modified/           # Temporary images with patched differences
│   ├── pdfs/               # Uploaded PDF files
│   ├── result/             # Calculated difference overlays
│   └── result_pdfs/        # Final compiled output PDF
└── README.md               # You are here!
```

---

## 💡 Notes & Troubleshooting

- **Java Setup**: If you encounter an error when uploading PDFs saying that Java is missing or cannot run, please ensure Java is installed and `JAVA_HOME` is correctly set in your environment variables.
- **Paths**: The directory paths for storing temp files are configured relative to the app workspace. If you move the project, the app will dynamically adapt to the workspace paths.

---

Happy comparing! Feel free to open an issue or submit a pull request if you want to help improve this tool.
