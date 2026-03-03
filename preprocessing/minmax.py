# 归一化
from sklearn.preprocessing import MinMaxScaler

# 准备模拟数据
x_train = [
    [90,2,10,40],
    [60,4,15,45],
    [75,3,13,46]
]

# 对数据进行规范化操作
# 1.创建归一化模型
mm_model = MinMaxScaler()
new_x_train = mm_model.fit_transform(X=x_train)

print(new_x_train)