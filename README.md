# Mouse Controller

A Python script to automate mouse movements and clicks, with real-time statistics and advanced features.

## Features
- Automatic mouse movement with random patterns
- Random left, right, middle, double, and hold (long) clicks
- Restrict mouse movement to a user-defined area
- Stealth mode: more human-like, less predictable movements
- Real-time statistics and reporting
- Hotkeys: Pause/resume movement, stop with mouse to top-left, Ctrl+C

## Requirements
- Python 3.7+
- [pyautogui](https://pypi.org/project/pyautogui/)
- [keyboard](https://pypi.org/project/keyboard/)

Install dependencies:
```bash
pip install pyautogui keyboard
```

## Usage
Run the script:
```bash
python mouse.py
```

### Controls
- **SPACE**: Pause/resume mouse movement
- **Move mouse to top-left**: Stop the program (fail-safe)
- **Ctrl+C**: Force stop

### Advanced Features
- **Double Clicks**: Randomly performs double clicks
- **Hold Clicks**: Randomly performs long (hold) clicks
- **Restricted Area**: Set the area where the mouse can move (edit in code or add UI/CLI in the future)
- **Stealth Mode**: Enable for more human-like, less predictable movement (edit in code or add UI/CLI in the future)

## Example Output
```
🖱️  CONTROLADOR DE MOUSE COM CONTADOR DE CLICKS
============================================================
This script will:
• Move the mouse automatically
• Perform random clicks (left, right, middle, double, hold)
• Count all clicks
• Show real-time statistics

• SPACE: Pause/resume movement
• Move mouse to top-left: Stop program
• Ctrl+C: Force stop

Press ENTER to start...
```

## Customization
- To change the restricted area or enable stealth mode, edit the variables at the top of `mouse.py`.

## License
MIT License

