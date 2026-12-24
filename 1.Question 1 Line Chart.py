#1.LINE CHART

import matplotlib.pyplot as plt
plt.title("Monthly Sales Report")
x=['jan' ,'feb' ,'mar' ,'apr' ,'may' ]
y=[ 100 , 150 ,120 ,200 , 250]
plt.plot( x , y  ,linestyle= ":", marker = "D", color="red")
plt.xlabel("Month" )
plt.ylabel("sales" )
plt.show()
