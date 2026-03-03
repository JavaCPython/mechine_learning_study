# KNN:如果一个样本在特征空间中k个最相似的样本中的大多数属于某一个类别x，那么这个样本也属于这个类别x
from sklearn.neighbors import KNeighborsClassifier

# 准备数据(模拟数据)
# 特征数据x
x_train = [[0],[1],[2],[3]]
x_test = [[4]]
# 标签数据y（1垃圾邮件  0正常邮件）其中0和1是标签索引
y_train = [0, 0, 0, 1]

# 创建分类模型
knn_model = KNeighborsClassifier(n_neighbors=3)

knn_model.fit(x_train, y_train)

y_pred = knn_model.predict(x_test)

print("分类预测结果为:",y_pred)