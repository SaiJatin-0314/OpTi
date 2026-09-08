import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split

data = pd.read_csv("MavHr.csv")

x = data[['Hours']]
y = data['Marks']

x_train, x_test, y_train, y_test = train_test_split(
    x, y ,test_size = 0.2, random_state = 42
)

from sklearn.linear_model import LinearRegression

model = LinearRegression()

model.fit(x_train, y_train)

y_pred = model.predict(x_test)

print("Actual values : ", y_test.values)
print("Predicted values : ", y_pred)

plt.scatter(x,y)
plt.plot(x,model.predict(x))
plt.xlabel("Hours")
plt.ylabel("Marks")
plt.title("Simple Linear Regression")
plt.show()