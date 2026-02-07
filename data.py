import pandas as pd
import numpy as np

# Set random seed for reproducibility
np.random.seed(42)

# Number of samples per class
samples_per_class = 60

# Create synthetic data for each flower type
setosa = pd.DataFrame({
    "sepal_length": np.random.normal(5.0, 0.35, samples_per_class),
    "sepal_width": np.random.normal(3.5, 0.3, samples_per_class),
    "petal_length": np.random.normal(1.4, 0.2, samples_per_class),
    "petal_width": np.random.normal(0.2, 0.1, samples_per_class),
    "species": "setosa"
})

versicolor = pd.DataFrame({
    "sepal_length": np.random.normal(5.9, 0.4, samples_per_class),
    "sepal_width": np.random.normal(2.8, 0.3, samples_per_class),
    "petal_length": np.random.normal(4.2, 0.4, samples_per_class),
    "petal_width": np.random.normal(1.3, 0.2, samples_per_class),
    "species": "versicolor"
})

virginica = pd.DataFrame({
    "sepal_length": np.random.normal(6.5, 0.45, samples_per_class),
    "sepal_width": np.random.normal(3.0, 0.3, samples_per_class),
    "petal_length": np.random.normal(5.5, 0.45, samples_per_class),
    "petal_width": np.random.normal(2.0, 0.25, samples_per_class),
    "species": "virginica"
})

# Combine all classes
df = pd.concat([setosa, versicolor, virginica], ignore_index=True)

# Optional: round values to 2 decimals
df.iloc[:, :-1] = df.iloc[:, :-1].round(2)

# Save to CSV
df.to_csv("dataset.csv", index=False)

print("dataset.csv")
