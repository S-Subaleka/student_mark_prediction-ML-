import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Dataset
X = np.array([[1], [2], [3], [4], [5]])
y = np.array([35, 40, 50, 55, 65])

# Create model
model = LinearRegression()

# Train model
model.fit(X, y)

# Predict values
y_pred = model.predict(X)

# Plot actual data
plt.scatter(X, y, color="blue", label="Actual marks")

# Plot regression line
plt.plot(X, y_pred, color="red", label="Regression line")

plt.xlabel("Hours Studied")
plt.ylabel("Student Marks")
plt.title("Student Mark Prediction")

plt.legend()
# Save the plot
plt.savefig("student_mark_prediction.png", dpi=300, bbox_inches="tight")
plt.show()