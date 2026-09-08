import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("house.csv")

x = data[['Area','Bedrooms','Bathrooms']]
y = data ['Price']

from sklearn.model_selection import train_test_split

x_train,x_test,y_train,y_test = train_test_split(
    x,y,train_size = 0.2, random_state = 42
)

from sklearn.linear_model import LinearRegression
model = LinearRegression()

model.fit(x_train,y_train)

y_pred = model.predict(x_test)

print("Actual value :",y_test.values)
print("Predicted value :",y_pred)

