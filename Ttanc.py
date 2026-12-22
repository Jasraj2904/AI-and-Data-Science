import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statistics as stats
import seaborn as sns
data = pd.read_csv("Titanic Dataset.csv")
data.head()
median_age = np.median(data['Age'])
print("Median Age:", median_age)
median_fare = np.median(data['Fare'])
mode_age = stats.mode(data['Age'])
print("Mode Age:", mode_age)
print("Median Fare:", median_fare)
mode_class = stats.mode(data['Pclass'])
print("Mode of Passenger Class:", mode_class)
mode_gender = data['Gender'].value_counts().index[0]
print("Mode of Gender:", mode_gender)