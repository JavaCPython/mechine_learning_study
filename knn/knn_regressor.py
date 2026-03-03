from sklearn.neighbors import KNeighborsRegressor

# 准备数据(模拟数据)
# 特征数据x
x_train = [[0],[1],[2],[3]]
x_test = [[4]]
# 标签数据y（房价）
y_train = [0, 0, 0, 1]

# 创建分类模型
knn_model = KNeighborsRegressor(n_neighbors=3)

knn_model.fit(x_train, y_train)

y_pred = knn_model.predict(x_test)

print("回归预测结果为:",y_pred)