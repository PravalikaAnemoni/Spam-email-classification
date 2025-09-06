import pandas as pd
import numpy as np
import pickle
import string
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import warnings
warnings.filterwarnings('ignore')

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

def main():
    print("=" * 60)
    print("SMS/Email Spam Classifier - Model Training")
    print("=" * 60)
    
    # Load dataset
    print("\n1. Loading dataset...")
    encodings = ['utf-8', 'latin-1', 'cp1252', 'iso-8859-1']
    df = None
    
    for encoding in encodings:
        try:
            df = pd.read_csv('spam.csv', encoding=encoding)
            print(f"Dataset loaded successfully with {encoding} encoding!")
            break
        except (UnicodeDecodeError, FileNotFoundError):
            continue
    
    if df is None:
        print("Error: Could not load the dataset. Please ensure spam.csv exists in the current directory.")
        return
    
    print(f"Dataset shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    
    # Rename columns for clarity
    df.rename(columns={'v1': 'target', 'v2': 'text'}, inplace=True)
    
    # Check for missing values
    print(f"\nMissing values:\n{df.isnull().sum()}")
    
    # Remove any rows with missing text
    df = df.dropna(subset=['text'])
    print(f"Dataset shape after removing missing values: {df.shape}")
    
    # Check class distribution
    print(f"\nClass distribution:")
    print(df['target'].value_counts())
    print(f"Spam percentage: {(df['target'] == 'spam').mean() * 100:.2f}%")
    
    # Preprocess text data
    print("\n2. Preprocessing text data...")
    df['transformed_text'] = df['text'].apply(transform_text)
    print("Text preprocessing completed!")
    
    # Prepare features and target
    X = df['transformed_text']
    y = df['target'].map({'ham': 0, 'spam': 1})  # Convert to binary: 0=ham, 1=spam
    
    # Split the data
    print("\n3. Splitting data into train and test sets...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"Training set size: {X_train.shape[0]}")
    print(f"Test set size: {X_test.shape[0]}")
    
    # Vectorize text data
    print("\n4. Vectorizing text data...")
    tfidf = TfidfVectorizer(max_features=3000)
    X_train_tfidf = tfidf.fit_transform(X_train)
    X_test_tfidf = tfidf.transform(X_test)
    print(f"TF-IDF matrix shape: {X_train_tfidf.shape}")
    
    # Train the model
    print("\n5. Training Multinomial Naive Bayes model...")
    model = MultinomialNB()
    model.fit(X_train_tfidf, y_train)
    print("Model training completed!")
    
    # Make predictions
    print("\n6. Evaluating model...")
    y_pred = model.predict(X_test_tfidf)
    
    # Calculate accuracy
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Test Accuracy: {accuracy:.4f}")
    
    # Classification report
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=['Ham', 'Spam']))
    
    # Confusion matrix
    print("\nConfusion Matrix:")
    cm = confusion_matrix(y_test, y_pred)
    print(cm)
    
    # Save the model and vectorizer
    print("\n7. Saving model and vectorizer...")
    with open('model.pkl', 'wb') as f:
        pickle.dump(model, f)
    
    with open('vectorizer.pkl', 'wb') as f:
        pickle.dump(tfidf, f)
    
    print("Model and vectorizer saved successfully!")
    print("Files created:")
    print("- model.pkl")
    print("- vectorizer.pkl")
    
    # Test the saved model
    print("\n8. Testing saved model...")
    test_messages = [
        "Free entry in 2 a wkly comp to win FA Cup final tkts 21st May 2005. Text FA to 87121",
        "Hey, how are you doing today?",
        "Congratulations! You've won $1000! Click here to claim your prize!",
        "Can we meet for lunch tomorrow?"
    ]
    
    print("\nTesting with sample messages:")
    for i, msg in enumerate(test_messages, 1):
        transformed_msg = transform_text(msg)
        vectorized_msg = tfidf.transform([transformed_msg])
        prediction = model.predict(vectorized_msg)[0]
        prediction_text = "Spam" if prediction == 1 else "Ham"
        print(f"{i}. \"{msg[:50]}...\" -> {prediction_text}")
    
    print("\n" + "=" * 60)
    print("Training completed successfully!")
    print("You can now run: streamlit run app.py")
    print("=" * 60)

if __name__ == "__main__":
    main()


