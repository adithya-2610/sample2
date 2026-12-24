#Question 3: bar chart
import matplotlib.pyplot as plt
Products=[ "Laptop" ," Mobile" , "Tablet" , "Headphone" ]
Units_solid=[ 25 , 40 , 15 , 30 ]
plt.bar (Products, Units_solid,color= "green")
plt.xlabel("Products")
plt.ylabel("Units solid")
plt.title("Product sales")
plt.grid(True)
plt.show()
