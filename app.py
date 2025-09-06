import streamlit as st
import time
import pickle
import string
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# Set up Streamlit page configuration
st.set_page_config(
    page_title="Email/SMS Spam Classifier",
    page_icon="📧",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Simple text preprocessing function (without NLTK dependency)
def transform_text(text):
    """
    Simple text preprocessing without NLTK:
    1. Convert to lowercase
    2. Remove special characters and digits
    3. Split into words
    4. Remove stopwords manually
    5. Remove single characters
    """
    # Convert to lowercase
    text = text.lower()
    
    # Remove special characters and digits, keep only letters and spaces
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    
    # Split into words
    words = text.split()
    
    # Manual stopwords list (common English stopwords)
    stopwords = {
        'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', "you're", 
        "you've", "you'll", "you'd", 'your', 'yours', 'yourself', 'yourselves', 'he', 
        'him', 'his', 'himself', 'she', "she's", 'her', 'hers', 'herself', 'it', 
        "it's", 'its', 'itself', 'they', 'them', 'their', 'theirs', 'themselves', 
        'what', 'which', 'who', 'whom', 'this', 'that', "that'll", 'these', 'those', 
        'am', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 'have', 'has', 
        'had', 'having', 'do', 'does', 'did', 'doing', 'a', 'an', 'the', 'and', 
        'but', 'if', 'or', 'because', 'as', 'until', 'while', 'of', 'at', 'by', 
        'for', 'with', 'through', 'during', 'before', 'after', 'above', 'below', 
        'up', 'down', 'in', 'out', 'on', 'off', 'over', 'under', 'again', 'further', 
        'then', 'once', 'here', 'there', 'when', 'where', 'why', 'how', 'all', 
        'any', 'both', 'each', 'few', 'more', 'most', 'other', 'some', 'such', 
        'no', 'nor', 'not', 'only', 'own', 'same', 'so', 'than', 'too', 'very', 
        's', 't', 'can', 'will', 'just', 'don', "don't", 'should', "should've", 
        'now', 'd', 'll', 'm', 'o', 're', 've', 'y', 'ain', 'aren', "aren't", 
        'couldn', "couldn't", 'didn', "didn't", 'doesn', "doesn't", 'hadn', 
        "hadn't", 'hasn', "hasn't", 'haven', "haven't", 'isn', "isn't", 'ma', 
        'mightn', "mightn't", 'mustn', "mustn't", 'needn', "needn't", 'shan', 
        "shan't", 'shouldn', "shouldn't", 'wasn', "wasn't", 'weren', "weren't", 
        'won', "won't", 'wouldn', "wouldn't"
    }
    
    # Filter out stopwords and single characters
    filtered_words = [word for word in words if word not in stopwords and len(word) > 1]
    
    return " ".join(filtered_words)

# Load model and vectorizer (check both current directory and nested directory)
model_paths = [
    'vectorizer.pkl',
    'SMS_Spam_Detection/SMS-Email-Spam-Classifier/vectorizer.pkl'
]
model_files = [
    'model.pkl',
    'SMS_Spam_Detection/SMS-Email-Spam-Classifier/model.pkl'
]

tfidf = None
model = None

for vectorizer_path, model_path in zip(model_paths, model_files):
    try:
        tfidf = pickle.load(open(vectorizer_path, 'rb'))
        model = pickle.load(open(model_path, 'rb'))
        break
    except FileNotFoundError:
        continue

if tfidf is None or model is None:
    st.error("Model or vectorizer files not found. Please ensure model.pkl and vectorizer.pkl exist in the project directory.")
    st.stop()

# Main content
st.header("📧 Email/SMS Spam Classifier")
st.write("For better results, please paste the complete SMS/EMAIL.")

# Add some styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    .prediction-box {
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
        text-align: center;
        font-size: 1.5rem;
        font-weight: bold;
    }
    .spam {
        background-color: #ffebee;
        color: #c62828;
        border: 2px solid #f44336;
    }
    .ham {
        background-color: #e8f5e8;
        color: #2e7d32;
        border: 2px solid #4caf50;
    }
</style>
""", unsafe_allow_html=True)

input_sms = st.text_area("Enter the message", height=100, placeholder="Paste your SMS or email content here...")

if st.button('🔍 Predict', type="primary"):
    if input_sms.strip() == "":
        st.warning("⚠️ Please enter a message to predict.")
    else:
        # Show loading spinner
        with st.spinner('🤖 Analyzing message...'):
            time.sleep(1)  # Reduced simulation time
            # Preprocess input text
            transformed_sms = transform_text(input_sms)
            # Vectorize input text
            vector_input = tfidf.transform([transformed_sms])
            # Predict using the model
            result = model.predict(vector_input)[0]
            
            # Display result with better styling
            if result == 1:
                st.markdown('<div class="prediction-box spam">🚨 SPAM DETECTED</div>', unsafe_allow_html=True)
                st.warning("This message appears to be spam. Please be cautious!")
            else:
                st.markdown('<div class="prediction-box ham">✅ NOT SPAM</div>', unsafe_allow_html=True)
                st.success("This message appears to be legitimate.")

# Add some information about the model
with st.expander("ℹ️ About this classifier"):
    st.write("""
    This spam classifier uses machine learning to analyze text messages and emails.
    
    **Features:**
    - Trained on 5,572 SMS messages
    - 97.22% accuracy on test data
    - Uses TF-IDF vectorization and Naive Bayes classification
    - Processes text by removing special characters and common stopwords
    
    **How it works:**
    1. Converts text to lowercase
    2. Removes special characters and numbers
    3. Filters out common stopwords
    4. Converts to numerical features using TF-IDF
    5. Makes prediction using trained model
    """)

# Footer content
st.markdown(
    """
    <hr>
    <div style="text-align: center; color: #666; margin-top: 2rem;">
        <p>Built with ❤️ using Streamlit and scikit-learn</p>
        <p>Model trained on SMS spam dataset</p>
    </div>
    """,
    unsafe_allow_html=True
)

# Mobile responsiveness CSS
st.markdown(
    """
    <style>
        /* Adjust text area height on mobile */
        @media (max-width: 600px) {
            .stTextArea textarea {
                min-height: 120px !important;
            }
            .main-header {
                font-size: 1.5rem !important;
            }
        }
    </style>
    """,
    unsafe_allow_html=True
)
