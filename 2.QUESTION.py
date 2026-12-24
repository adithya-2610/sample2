
#2.Question 2: Scatter Plot
import matplotlib.pyplot as plt
x=['A','B','C','D','E']
y=[80,65,90,70,85]
z=[75,70,85,60,95] 
plt.scatter (x, y , marker="D",color="r", label="maths")
plt.scatter (x, z , marker="+",color="blue",label="science")
plt.legend()
plt.title("student mark comparison") 
plt.show()
