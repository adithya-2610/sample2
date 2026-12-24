#5.Question : pie chart
import matplotlib.pyplot as plt
category = ["Rent", "Food", "Transport", "Shopping", "Savings"]
amount = [10000, 5000, 2000, 3000, 5000]
explode = (0.1, 0, 0, 0, 0)
colors = ["pink", "cyan", "orange", "lightgreen", "purple"]
plt.pie(
    amount,
    labels=category,
    explode=explode,
    colors=colors,
    autopct='%1.1f%%',
    shadow=True
)
plt.legend()
plt.title("Monthly Expense Distribution")
plt.show()


