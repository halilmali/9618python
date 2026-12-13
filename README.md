# Cambridge 9618 Paper 4 Mastery Studio

An interactive Python learning and exam-preparation web application for **Cambridge International AS & A Level Computer Science (9618) — Paper 4 (Practical)**.

## Coverage
- **Bridge 11–14**: Paper 4 Python conventions, `# DECLARE` comments, fixed-size 1D/2D arrays, `REPEAT...UNTIL`, `BYREF`, records, and string slicing (`MID`/`LEFT`/`RIGHT`).
- **19.1 Searching & Sorting**: Linear Search, Iterative & Recursive Binary Search, Optimised Bubble Sort (including object arrays), Insertion Sort.
- **19.1 Linear ADTs**: Bounded Stack (`TopPointer`), Circular Queue (`% MaxSize`, `NumberItems`), Array-Based Ordered Linked List (`Node` + `StartPointer` + `EmptyList`).
- **19.1 Non-Linear ADTs & Hashing**: Binary Search Tree (2D array & `TreeNode` objects), Pre/In/Post-order traversals, Hash Tables with Linear Probing.
- **19.2 Recursion**: Base/recursive cases, call stack winding/unwinding (`Unknown(X, Y)`), recursive vs iterative conversion, recursive digit sum & palindrome.
- **20.1 Object-Oriented Programming**: Private attributes (`self.__Attr`), getters/setters with validation, inheritance, `super()`, polymorphism, containment.
- **20.2 File Processing & Exception Handling**: Multi-line & CSV text files, `try/except FileNotFoundError` & `ValueError`, Random-Access binary files (`struct`, `r+b`, `seek()`).
- **75-Mark Paper 4 Mock Exam**: 3 exam-standard 25-mark questions with a 2h 30m timer, auto-grader, and downloadable Markdown Evidence Document.

## Quick Start

```bash
python app.py
```

Then open **http://localhost:8000** in your browser.

### Development Mode (Frontend Hot Reload)
```bash
# Terminal 1: Backend API
python app.py

# Terminal 2: Vite React Dev Server
cd frontend
npm run dev
```

### Run Verification Tests
```bash
python -m pytest -v
```

## Deploy to GitHub Pages (100% Static + In-Browser Python via Pyodide)
This repository includes a pre-configured GitHub Actions workflow at `.github/workflows/deploy.yml` and an in-browser Python 3 WebAssembly engine (`frontend/public/pyodide-worker.js`) so all lessons, file-I/O tasks, and auto-graded questions run directly in the browser with no backend server required.

1. Push this repository to GitHub on the `main` branch.
2. In your GitHub repository, go to **Settings → Pages**.
3. Under **Build and deployment → Source**, select **GitHub Actions**.
4. The workflow automatically exports `curriculum.json`, builds `frontend/dist`, and publishes your live site!

