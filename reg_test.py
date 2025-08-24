from regression import Regression


x = [100, 200, 300, 400, 500, 600]
y = [1.4, 3.1, 4.8, 5.5, 6.4, 8.1]

reg = Regression(x, y)

print(reg.table)
print(reg)

