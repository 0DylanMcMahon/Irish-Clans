# Virtual Environment Guide

## ✅ Virtual Environment Created!

Your project now has an isolated Python environment in the `venv/` folder.

---

## Quick Start

### Option 1: Use the Batch File (Easiest!)
Just double-click: **`run.bat`**

### Option 2: Manual Activation

**Activate the virtual environment:**
```cmd
venv\Scripts\activate
```

**Run the app:**
```cmd
python app.py
```

**Deactivate when done:**
```cmd
deactivate
```

---

## What's Installed

The virtual environment includes:
- Flask 3.1.2
- Requests 2.32.5
- Werkzeug 3.1.3
- All dependencies

---

## Troubleshooting

### If `run.bat` doesn't work:
1. Open Command Prompt in this folder
2. Run: `venv\Scripts\python.exe app.py`

### If you need to reinstall packages:
```cmd
venv\Scripts\python.exe -m pip install flask requests werkzeug
```

### Check Python version:
```cmd
venv\Scripts\python.exe --version
```

---

## Benefits of Virtual Environment

✅ **Isolated**: Doesn't affect your system Python
✅ **Clean**: All dependencies in one place
✅ **Portable**: Can be recreated anytime
✅ **Safe**: Won't conflict with other projects

---

## Files to Ignore in Git

The `venv/` folder should be in `.gitignore` (already configured)
