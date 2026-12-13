# Interactive Sum Application

This is a simple PySide6 application that allows you to interactively sum a number.

## Features

- Increment the number by 1 with a button.
- Automatically increment the number with a timer.
- Stop the automatic increment.
- Reset the number to 0.
- Set the number to infinity with a "Boom" button.

## How to Run

1. Make sure you have Python installed.
2. Install the required library:
   ```bash
   pip install PySide6
   ```
3. Run the main application file:
   ```bash
   python Interactive Sum App.py
   ```

The application window should appear.

## Recent Updates

- The app checks for PySide6 before starting and asks before installing it with pip.
- If pipx is detected, the app explains that pipx is not suitable for this library and, when `ensurepip` is available, offers to enable pip instead.
- Automatic counting now updates once per second to avoid unnecessary CPU usage.
