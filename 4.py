
#4.histogram

import matplotlib.pyplot as plt

scores = [45, 55, 60, 65, 70, 72, 75,80, 82, 85, 88, 90, 92, 95, 50, 68, 73,78, 84, 89]
plt.hist( scores , bins=5,color= "orange")
plt.xlabel("scores")
plt.ylabel("frequency")
plt.title("Distribution of Exam Scores")
plt.show()
