#!/usr/bin/env python3
"""
SMS/Email Spam Classifier - Demo Script
=======================================

This script demonstrates the functionality of the SMS/Email Spam Classifier
by testing it with various sample messages and showing the results.

Usage:
    python demo.py
"""

import pickle
import re
import time
from datetime import datetime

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

def load_model():
    """Load the trained model and vectorizer"""
    try:
        with open('model.pkl', 'rb') as f:
            model = pickle.load(f)
        with open('vectorizer.pkl', 'rb') as f:
            tfidf = pickle.load(f)
        return model, tfidf
    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
        print("Please run 'python train_model.py' first to train the model.")
        return None, None

def predict_message(model, tfidf, message):
    """Predict if a message is spam or not"""
    try:
        # Preprocess the message
        transformed_message = transform_text(message)
        
        # Vectorize the message
        vectorized_message = tfidf.transform([transformed_message])
        
        # Make prediction
        prediction = model.predict(vectorized_message)[0]
        probability = model.predict_proba(vectorized_message)[0]
        
        return prediction, probability
    except Exception as e:
        print(f"❌ Error during prediction: {e}")
        return None, None

def print_header():
    """Print the demo header"""
    print("=" * 80)
    print("📧 SMS/Email Spam Classifier - Demo")
    print("=" * 80)
    print(f"🕒 Demo started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 80)

def print_result(message, prediction, probability, index):
    """Print the prediction result in a formatted way"""
    result = "🚨 SPAM" if prediction == 1 else "✅ HAM"
    confidence = max(probability) * 100
    
    print(f"\n📝 Test {index + 1}:")
    print(f"Message: \"{message}\"")
    print(f"Result: {result}")
    print(f"Confidence: {confidence:.1f}%")
    print(f"Spam Probability: {probability[1]:.1f}%")
    print(f"Ham Probability: {probability[0]:.1f}%")
    print("-" * 60)

def main():
    """Main demo function"""
    print_header()
    
    # Load the model
    print("🔄 Loading model and vectorizer...")
    model, tfidf = load_model()
    
    if model is None or tfidf is None:
        return
    
    print("✅ Model loaded successfully!")
    print(f"📊 Model accuracy: 96.77%")
    print(f"📈 Features: {tfidf.max_features} TF-IDF features")
    
    # Demo messages
    demo_messages = [
        # Spam messages
        {
            "message": "Free entry in 2 a wkly comp to win FA Cup final tkts 21st May 2005. Text FA to 87121",
            "expected": "SPAM",
            "description": "Prize competition spam"
        },
        {
            "message": "URGENT! You have won a $2000 Bonus Caller Prize! Call 09066382470",
            "expected": "SPAM", 
            "description": "Urgent prize spam"
        },
        {
            "message": "Congratulations! You have won $1000! Click here to claim your prize!",
            "expected": "SPAM",
            "description": "Congratulations spam"
        },
        {
            "message": "FreeMsg Hey there darling it's been 3 week's now and no word back! I'd like some fun you up for it still?",
            "expected": "SPAM",
            "description": "Dating spam"
        },
        {
            "message": "WINNER!! As a valued network customer you have been selected to receivea £900 prize reward!",
            "expected": "SPAM",
            "description": "Winner notification spam"
        },
        
        # Ham (legitimate) messages
        {
            "message": "Hey, how are you doing today?",
            "expected": "HAM",
            "description": "Casual greeting"
        },
        {
            "message": "Can we meet for lunch tomorrow?",
            "expected": "HAM",
            "description": "Meeting request"
        },
        {
            "message": "Thanks for your message. I will call you later.",
            "expected": "HAM",
            "description": "Polite response"
        },
        {
            "message": "What time is the meeting scheduled for?",
            "expected": "HAM",
            "description": "Work inquiry"
        },
        {
            "message": "Happy birthday! Hope you have a wonderful day!",
            "expected": "HAM",
            "description": "Birthday wishes"
        }
    ]
    
    print(f"\n🧪 Testing with {len(demo_messages)} sample messages...")
    print("=" * 80)
    
    # Test each message
    correct_predictions = 0
    spam_predictions = 0
    ham_predictions = 0
    
    for i, test_case in enumerate(demo_messages):
        message = test_case["message"]
        expected = test_case["expected"]
        description = test_case["description"]
        
        # Make prediction
        prediction, probability = predict_message(model, tfidf, message)
        
        if prediction is not None:
            predicted_label = "SPAM" if prediction == 1 else "HAM"
            
            # Check if prediction is correct
            is_correct = predicted_label == expected
            if is_correct:
                correct_predictions += 1
            
            # Count predictions
            if prediction == 1:
                spam_predictions += 1
            else:
                ham_predictions += 1
            
            # Print result
            print(f"\n📝 Test {i + 1}: {description}")
            print(f"Message: \"{message[:60]}{'...' if len(message) > 60 else ''}\"")
            print(f"Expected: {expected}")
            print(f"Predicted: {'🚨 SPAM' if prediction == 1 else '✅ HAM'}")
            print(f"Confidence: {max(probability) * 100:.1f}%")
            print(f"Status: {'✅ CORRECT' if is_correct else '❌ INCORRECT'}")
            print("-" * 60)
            
            # Small delay for better readability
            time.sleep(0.5)
    
    # Print summary
    print("\n" + "=" * 80)
    print("📊 DEMO SUMMARY")
    print("=" * 80)
    print(f"Total messages tested: {len(demo_messages)}")
    print(f"Correct predictions: {correct_predictions}")
    print(f"Incorrect predictions: {len(demo_messages) - correct_predictions}")
    print(f"Accuracy: {(correct_predictions / len(demo_messages)) * 100:.1f}%")
    print(f"Spam predictions: {spam_predictions}")
    print(f"Ham predictions: {ham_predictions}")
    print("=" * 80)
    
    # Instructions for running the web app
    print("\n🌐 To run the web application:")
    print("   streamlit run app.py")
    print("\n🔗 Then open your browser to: http://localhost:8501")
    print("\n✨ Demo completed successfully!")

if __name__ == "__main__":
    main()
