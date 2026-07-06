from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix

emails = [
    "Congratulations! You have won a free iPhone. Click here now.",
    "Update your bank account immediately by clicking this link.",
    "Your PayPal account has been suspended. Verify your account.",
    "Meeting scheduled tomorrow at 10 AM.",
    "Please find the attached project report.",
    "Happy Birthday! Have a wonderful day.",
    "Urgent! Your account will be blocked. Login now.",
    "Win cash prizes by visiting this website.",
    "Let's have lunch together tomorrow.",
    "Your order has been shipped successfully."
]


labels = [1, 1, 1, 0, 0, 0, 1, 1, 0, 0]

vectorizer = TfidfVectorizer(stop_words='english')
X = vectorizer.fit_transform(emails)
y = labels

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

model = MultinomialNB()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

new_email = ["Your account has been locked. Click here to verify immediately."]
new_features = vectorizer.transform(new_email)
prediction = model.predict(new_features)

print("\nTest Email:")
print(new_email[0])

if prediction[0] == 1:
    print("Prediction: Phishing")
else:
    print("Prediction: Safe")