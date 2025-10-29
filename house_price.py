import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import streamlit as st

# Streamlit Title
st.title("🏠 House Price Prediction App")

# Step 1: Load Data
df = pd.read_csv("data.csv")
st.write("✅ Data loaded successfully!")
st.write(df.head())

# Step 2: Split features and target
X = df[['area', 'bedrooms', 'bathrooms']]
y = df['price']

# Step 3: Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 4: Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Step 5: Model Score
score = model.score(X_test, y_test)
st.write(f"📈 **Model Accuracy:** {score:.2f}")

# Step 6: User Input for Prediction
st.subheader("🔮 Predict House Price")

area = st.number_input("Enter Area (sqft)", value=2000)
bedrooms = st.number_input("Enter Number of Bedrooms", value=3)
bathrooms = st.number_input("Enter Number of Bathrooms", value=2)

# Predict Button
if st.button("Predict"):
    predicted_price = model.predict([[area, bedrooms, bathrooms]])
    st.success(f"🏠 **Predicted Price:** {predicted_price[0]:.2f}")
