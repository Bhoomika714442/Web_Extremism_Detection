from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix

def train_and_detect(data):
    # Reference labeled dataset (for accuracy & confusion matrix)
    train_texts = [
        "radical extremist attack",
        "terrorist propaganda spreading",
        "violent ideology promoted",
        "students studying together",
        "online education platform",
        "community peace event",
        "learning programming online",
        "healthy lifestyle discussion",
        "extremist violent group",
        "terror related content",
        "educational resources shared",
        "peaceful community meeting"
    ]

    train_labels = [1,1,1,0,0,0,0,0,1,1,0,0]

    vectorizer = TfidfVectorizer()
    X_train = vectorizer.fit_transform(train_texts)

    model = MultinomialNB()
    model.fit(X_train, train_labels)

    # Accuracy & confusion matrix
    train_pred = model.predict(X_train)
    acc = accuracy_score(train_labels, train_pred)
    cm = confusion_matrix(train_labels, train_pred)

    print("\nModel Accuracy on reference dataset:", round(acc*100,2), "%")
    print("Confusion Matrix:")
    print(cm)

    # Prediction on UNLABELED dataset
    X_test = vectorizer.transform(data['clean_text'])
    predictions = model.predict(X_test)

    data['prediction'] = ["Extremist" if p == 1 else "Non-Extremist" for p in predictions]

    print("\n--- INDIVIDUAL CONTENT ANALYSIS ---")
    for _, row in data.iterrows():
        print("Text:", row['text'])
        print("Prediction:", row['prediction'])
        print()

    # Dataset-level decision
    extremist_count = data[data['prediction'] == "Extremist"].shape[0]
    total = len(data)

    print("--- DATASET LEVEL ANALYSIS ---")
    print("Total texts analyzed:", total)
    print("Extremist contents detected:", extremist_count)
    print("Non-Extremist contents detected:", total - extremist_count)

    if extremist_count > 0:
        print("\nFINAL DECISION:")
        print("Extremist content spread detected in the dataset.")
    else:
        print("\nFINAL DECISION:")
        print("Dataset is free from extremist content.")

    return data