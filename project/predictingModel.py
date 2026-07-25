
#model
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import StandardScaler
import joblib

df = pd.read_csv("project/diabetes_dataset.csv")
print(df.head())

#Separate Features and Target
X = df.drop(columns=['Outcome'])
y = df["Outcome"]

#Split the Data
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

#Standardizing the data

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

#Train the Model

model = LogisticRegression(penalty='l2', C=0.6, solver='lbfgs')

model.fit(X_train, y_train)

#Test Accuracy
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
#print("Accuracy:", accuracy)

#Save the Model
joblib.dump(model, "diabetes_model.pkl")
