# Contributing to WallPilot

Thank you for your interest in contributing to WallPilot! 🎉

## How to Contribute

### Reporting Bugs
1. Check if the issue has already been reported in [Issues](../../issues)
2. If not, create a new issue with:
   - Clear description of the bug
   - Steps to reproduce
   - Expected vs actual behavior
   - Your OS and Python version
   - Screenshots if applicable

### Submitting Features
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Write your code with clear comments
4. Add tests for new functionality
5. Ensure all tests pass (`python -m pytest tests/`)
6. Commit with conventional commits (`feat:`, `fix:`, `docs:`, etc.)
7. Push to your fork (`git push origin feature/amazing-feature`)
8. Open a Pull Request

### Code Style
- Follow PEP 8 for Python code
- Use meaningful variable and function names
- Add docstrings to all public functions and classes
- Keep functions focused and under 50 lines when possible

### Commit Message Format
```
feat: add new wallpaper source support
fix: correct wallpaper scaling on multi-monitor setup
docs: update installation guide for macOS
refactor: simplify slideshow timer logic
test: add unit tests for config manager
```

## Development Setup

```bash
# Clone the repository
git clone https://github.com/gitstq/WallPilot.git
cd WallPilot

# Install dependencies
pip install PyQt6 psutil pytest

# Run tests
python -m pytest tests/ -v

# Run the application
python wallpilot.py
```

## Questions?
Feel free to open an issue for any questions or discussions!
