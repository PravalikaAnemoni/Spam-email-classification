# Contributing to SMS/Email Spam Classifier

Thank you for your interest in contributing to the SMS/Email Spam Classifier! This document provides guidelines and information for contributors.

## 🤝 How to Contribute

### 1. Fork the Repository
- Click the "Fork" button on the GitHub repository page
- Clone your fork locally:
  ```bash
  git clone https://github.com/your-username/SMS-Email-Spam-Classifier.git
  cd SMS-Email-Spam-Classifier
  ```

### 2. Set Up Development Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install development dependencies
pip install pytest black flake8 isort
```

### 3. Create a Branch
```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

### 4. Make Your Changes
- Follow the coding style guidelines
- Add tests for new features
- Update documentation as needed
- Ensure all tests pass

### 5. Test Your Changes
```bash
# Run the demo to ensure everything works
python simple_demo.py

# Run the comprehensive demo
python demo.py

# Test the web app
streamlit run app.py
```

### 6. Commit Your Changes
```bash
git add .
git commit -m "Add: Brief description of your changes"
```

### 7. Push and Create Pull Request
```bash
git push origin feature/your-feature-name
```

Then create a Pull Request on GitHub.

## 📝 Coding Guidelines

### Python Style
- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions small and focused

### Code Formatting
```bash
# Format code with black
black .

# Sort imports with isort
isort .

# Check for style issues with flake8
flake8 .
```

### Commit Messages
Use clear, descriptive commit messages:
- `Add: New feature description`
- `Fix: Bug fix description`
- `Update: Update existing feature`
- `Docs: Documentation changes`
- `Refactor: Code refactoring`

## 🧪 Testing

### Running Tests
```bash
# Run the simple demo
python simple_demo.py

# Run the comprehensive demo
python demo.py

# Test model training
python train_model.py
```

### Adding New Tests
When adding new features, include test cases in the demo scripts or create new test files.

## 📚 Documentation

### README Updates
- Update the README.md for any new features
- Include usage examples
- Update installation instructions if needed

### Code Documentation
- Add docstrings to new functions
- Include inline comments for complex logic
- Update the main README with new features

## 🐛 Reporting Issues

### Bug Reports
When reporting bugs, please include:
- Description of the issue
- Steps to reproduce
- Expected behavior
- Actual behavior
- Environment details (OS, Python version, etc.)

### Feature Requests
For feature requests, please include:
- Description of the feature
- Use case and motivation
- Any implementation ideas
- Screenshots or mockups if applicable

## 🏗️ Project Structure

```
SMS-Email-Spam-Classifier/
├── .github/
│   └── workflows/
│       └── ci.yml          # GitHub Actions CI/CD
├── app.py                  # Main Streamlit application
├── train_model.py          # Model training script
├── demo.py                 # Comprehensive demo
├── simple_demo.py          # Quick demo
├── model.pkl               # Trained model (generated)
├── vectorizer.pkl          # TF-IDF vectorizer (generated)
├── spam.csv                # Training dataset
├── requirements.txt        # Python dependencies
├── setup.py                # Package setup
├── .gitignore              # Git ignore rules
├── CONTRIBUTING.md         # This file
├── LICENSE                 # MIT License
└── README.md               # Project documentation
```

## 🎯 Areas for Contribution

### High Priority
- [ ] Add more preprocessing options
- [ ] Implement different ML algorithms
- [ ] Add model evaluation metrics
- [ ] Create API endpoints
- [ ] Add batch processing

### Medium Priority
- [ ] Improve UI/UX design
- [ ] Add more demo datasets
- [ ] Create Docker container
- [ ] Add logging functionality
- [ ] Implement model versioning

### Low Priority
- [ ] Add internationalization
- [ ] Create mobile app
- [ ] Add real-time monitoring
- [ ] Implement A/B testing

## 📞 Getting Help

- Open an issue for questions or discussions
- Check existing issues and pull requests
- Review the README.md for common questions

## 📄 License

By contributing to this project, you agree that your contributions will be licensed under the MIT License.

## 🙏 Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- Project documentation

Thank you for contributing to the SMS/Email Spam Classifier! 🎉
