from mpl_toolkits.mplot3d import Axes3D 
import matplotlib.pyplot as plt 
import numpy as np 
x = [1, 2, 3, 4, 5] 
y = [5, 6, 2, 3, 13] 
z = [2, 3, 3, 3, 5] 

fig = plt. gure() 
ax = fig.add_subplot(111, projection='3d') 
ax.plot3D(x, y, z, color='blue') 
ax.set_title("Simple 3D Line Plot") 
plt.show()