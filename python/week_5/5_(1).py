import seaborn as sns
import matplotlib.pyplot as plt
# Load built-in dataset
data = sns.load_dataset("tips")
plt.scatter(data['day'], data['tip'])
plt.title("Scatter Plot")
plt.xlabel("Day")
plt.ylabel("Tip")
plt.show()