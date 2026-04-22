import json
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Đọc dữ liệu
with open("clean_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

texts = [item["text"] for item in data]
labels = [item["label"] for item in data]

# Chia dữ liệu
X_train, X_test, y_train, y_test = train_test_split(texts, labels, test_size=0.2)

# Vector hóa
vectorizer = CountVectorizer()
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# Train model
model = LogisticRegression()
model.fit(X_train_vec, y_train)

# Đánh giá
y_pred = model.predict(X_test_vec)
print("Accuracy:", accuracy_score(y_test, y_pred))

# Test thử
while True:
    text = input("Nhập câu: ")
    vec = vectorizer.transform([text])
    pred = model.predict(vec)
    print("→ Dự đoán:", pred[0])