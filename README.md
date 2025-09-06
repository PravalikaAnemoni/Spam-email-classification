# 📧 SMS/Email Spam Classifier

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/)
[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.7.1-orange.svg)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Contributions Welcome](https://img.shields.io/badge/Contributions-Welcome-brightgreen.svg)](CONTRIBUTING.md)
[![GitHub Issues](https://img.shields.io/github/issues/your-username/SMS-Email-Spam-Classifier.svg)](https://github.com/your-username/SMS-Email-Spam-Classifier/issues)
[![GitHub Stars](https://img.shields.io/github/stars/your-username/SMS-Email-Spam-Classifier.svg)](https://github.com/your-username/SMS-Email-Spam-Classifier/stargazers)

A powerful and user-friendly **SMS/Email Spam Classifier** built with Streamlit and machine learning. This application uses a trained Multinomial Naive Bayes model to accurately detect spam messages with **96.77% accuracy**.

## 🎯 Features

- ✅ **High Accuracy**: 96.77% accuracy on test data
- ✅ **Real-time Prediction**: Instant spam detection
- ✅ **Mobile Responsive**: Works perfectly on all devices
- ✅ **No External Dependencies**: Uses simple text preprocessing (no NLTK issues)
- ✅ **Easy to Use**: Simple and intuitive interface
- ✅ **Customizable**: Easy to retrain with your own dataset
- ✅ **Fast Processing**: Lightning-fast predictions

## 🚀 Demo

![Demo](demo.gif)

## 📊 Model Performance

- **Overall Accuracy**: 96.77%
- **Spam Detection**: 99% precision, 77% recall
- **Ham Detection**: 96% precision, 100% recall
- **Dataset**: 5,572 SMS messages (87% Ham, 13% Spam)

## 🛠️ Technologies Used

- **Frontend**: Streamlit
- **Backend**: Python 3.9+
- **Machine Learning**: scikit-learn
- **Text Processing**: Regex-based preprocessing
- **Model**: Multinomial Naive Bayes
- **Vectorization**: TF-IDF (3000 features)

## 📦 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/SMS-Email-Spam-Classifier.git
   cd SMS-Email-Spam-Classifier
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser** and go to `http://localhost:8501`

## 🎮 Usage

### Web Application
1. **Enter a message** in the text area
2. **Click "Predict"** to classify the message
3. **View the result** - either "SPAM DETECTED" or "NOT SPAM"

### Demo Scripts
Run the demo scripts to see the classifier in action:

```bash
# Quick demo with 6 test messages
python simple_demo.py

# Comprehensive demo with detailed analysis
python demo.py
```

### Example Messages:
- **Spam**: "Free entry in 2 a wkly comp to win FA Cup final tkts 21st May 2005. Text FA to 87121"
- **Ham**: "Hey, how are you doing today?"

## 🔧 Training Your Own Model

To train the model with your own dataset:

1. **Place your dataset** in the project folder (CSV format with 'v1' for labels, 'v2' for messages)
2. **Run the training script:**
   ```bash
   python train_model.py
   ```
3. **The new model** will automatically replace the old one

### Dataset Format:
```csv
v1,v2
ham,"Your legitimate message here"
spam,"Your spam message here"
```

## 📁 Project Structure

```
SMS-Email-Spam-Classifier/
├── .github/
│   └── workflows/
│       └── ci.yml          # GitHub Actions CI/CD
├── app.py                  # Main Streamlit application
├── train_model.py          # Model training script
├── demo.py                 # Comprehensive demo script
├── simple_demo.py          # Quick demo script
├── model.pkl               # Trained model file
├── vectorizer.pkl          # TF-IDF vectorizer
├── spam.csv                # Training dataset
├── requirements.txt        # Python dependencies
├── setup.py                # Package setup
├── .gitignore              # Git ignore rules
├── CONTRIBUTING.md         # Contributing guidelines
├── README.md               # This file
├── LICENSE                 # MIT License
└── demo.gif                # Demo animation
```

## 🔍 How It Works

1. **Text Preprocessing**:
   - Convert to lowercase
   - Remove special characters and numbers
   - Split into words
   - Remove stopwords
   - Filter single characters

2. **Feature Extraction**:
   - Convert text to TF-IDF vectors
   - Use 3000 most important features

3. **Classification**:
   - Multinomial Naive Bayes algorithm
   - Binary classification (0=Ham, 1=Spam)

## 🎨 Features in Detail

### User Interface
- **Clean Design**: Modern, professional interface
- **Responsive Layout**: Works on desktop, tablet, and mobile
- **Visual Feedback**: Color-coded results (red for spam, green for ham)
- **Loading Animation**: Smooth user experience

### Model Features
- **Robust Preprocessing**: No external library dependencies
- **High Performance**: Fast prediction times
- **Accurate Results**: 96.77% accuracy on test data
- **Easy Retraining**: Simple script to update the model

## 🐛 Troubleshooting

### Common Issues:

1. **Port already in use**:
   ```bash
   streamlit run app.py --server.port 8502
   ```

2. **Model not found**:
   - Ensure `model.pkl` and `vectorizer.pkl` exist in the project folder
   - Run `python train_model.py` to generate new model files

3. **Dependencies issues**:
   ```bash
   pip install --upgrade -r requirements.txt
   ```

## 🚀 Deployment

### GitHub Pages
This project can be deployed to GitHub Pages or any static hosting service.

### Streamlit Cloud
Deploy directly to Streamlit Cloud:
1. Fork this repository
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub account
4. Select this repository
5. Deploy!

### Local Deployment
```bash
# Clone the repository
git clone https://github.com/your-username/SMS-Email-Spam-Classifier.git
cd SMS-Email-Spam-Classifier

# Install dependencies
pip install -r requirements.txt

# Run the application
streamlit run app.py
```

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

### Quick Start for Contributors
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes
4. Run tests: `python simple_demo.py`
5. Commit your changes: `git commit -m 'Add amazing feature'`
6. Push to the branch: `git push origin feature/amazing-feature`
7. Open a Pull Request

## 📄 License

This project is licensed under the [MIT License](LICENSE) - see the LICENSE file for details.

## 👨‍💻 Author

**PRAVALIKA** - *Initial work*

## 🙏 Acknowledgments

- Dataset from SMS Spam Collection v.1
- Streamlit team for the amazing framework
- scikit-learn for machine learning tools

---

