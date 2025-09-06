import pickle
import re

def transform_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    words = text.split()
    stopwords = {'i', 'me', 'my', 'we', 'our', 'you', 'your', 'he', 'him', 'his', 'she', 'her', 'it', 'its', 'they', 'them', 'their', 'what', 'which', 'who', 'this', 'that', 'am', 'is', 'are', 'was', 'were', 'be', 'been', 'have', 'has', 'had', 'do', 'does', 'did', 'a', 'an', 'the', 'and', 'but', 'if', 'or', 'because', 'as', 'of', 'at', 'by', 'for', 'with', 'in', 'on', 'to', 'from', 'up', 'down', 'out', 'off', 'over', 'under', 'again', 'further', 'then', 'once', 'here', 'there', 'when', 'where', 'why', 'how', 'all', 'any', 'both', 'each', 'few', 'more', 'most', 'other', 'some', 'such', 'no', 'nor', 'not', 'only', 'own', 'same', 'so', 'than', 'too', 'very', 'can', 'will', 'just', 'should', 'now', 'd', 'll', 'm', 'o', 're', 've', 'y'}
    filtered_words = [word for word in words if word not in stopwords and len(word) > 1]
    return " ".join(filtered_words)

print("🚀 SMS/Email Spam Classifier - Quick Demo")
print("=" * 50)

try:
    with open('model.pkl', 'rb') as f:
        model = pickle.load(f)
    with open('vectorizer.pkl', 'rb') as f:
        tfidf = pickle.load(f)
    print("✅ Model loaded successfully!")
except FileNotFoundError:
    print("❌ Model files not found. Run 'python train_model.py' first.")
    exit()

test_messages = [
    "Free entry in 2 a wkly comp to win FA Cup final tkts 21st May 2005. Text FA to 87121",
    "Hey, how are you doing today?",
    "Congratulations! You have won $1000! Click here to claim your prize!",
    "Can we meet for lunch tomorrow?",
    "URGENT! You have won a $2000 Bonus Caller Prize! Call 09066382470",
    "Thanks for your message. I will call you later."
]

print(f"\n🧪 Testing {len(test_messages)} messages...\n")

for i, msg in enumerate(test_messages, 1):
    transformed = transform_text(msg)
    vectorized = tfidf.transform([transformed])
    prediction = model.predict(vectorized)[0]
    probability = model.predict_proba(vectorized)[0]
    
    result = "🚨 SPAM" if prediction == 1 else "✅ HAM"
    confidence = max(probability) * 100
    
    print(f"{i}. {msg[:50]}{'...' if len(msg) > 50 else ''}")
    print(f"   Result: {result} (Confidence: {confidence:.1f}%)")
    print()

print("🌐 To run the full web app: streamlit run app.py")
print("🔗 Then visit: http://localhost:8501")
