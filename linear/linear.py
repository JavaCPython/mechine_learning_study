from sklearn.linear_model import LinearRegression

# 准备数据
x_train = [[160], [166], [172], [174], [180]]
y_train = [56.3, 60.6, 65.1, 68.5, 75]

# 预测数据
x_test = [[176]]

# 准备模型
model = LinearRegression()

# 模型训练
model.fit(x_train, y_train)

print(f"最优的斜率k是{model.coef_}")
print(f"最优的偏置是{model.intercept_}")

# 模型预测
result = model.predict(x_test)
print("预测的结果为",result)

# 手动套入公式
y_pred = model.coef_[0] * x_test[0][0] + model.intercept_
print(f"手动计算结果{y_pred}")