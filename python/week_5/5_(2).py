import pandas as pd 
data=pd.read_csv("tips.csv") 
#scatter plot with day against tip 
plt.bar(data['day'],data['tip']) 
#adding title to the plot 
plt.title("Bar Plot") 
#Setting the X and Y Labels 
plt.xlabel('Day')
plt.ylabel('Tip')
plt.show()