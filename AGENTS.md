## Cursor Cloud specific instructions

This is a minimal single-file Python Tkinter desktop app (`przypominacz.py`) — a water drinking reminder.

### Requirements
- Python 3.12+ (pre-installed on the VM)
- `python3-tk` system package (installed via update script)
- Xvfb for headless GUI testing

### Running the app
```bash
export DISPLAY=:99
Xvfb :99 -screen 0 1024x768x24 &
python3 przypominacz.py
```

### Linting
```bash
python3 -m py_compile przypominacz.py
python3 -m pyflakes przypominacz.py
```

### Notes
- There are no automated tests, no build system, and no external dependencies beyond the standard library + tkinter.
- The reminder interval is set to 15 seconds in the source code (comment says "co godzinę" / every hour — the 15s is for testing).
- Xvfb must be running before launching the app in the headless cloud environment.
