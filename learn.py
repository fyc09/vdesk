import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

iris_dataset = load_iris()

x_train,x_test,y_train,y_test=train_test_split(iris_dataset['data'],iris_dataset['target'],random_state=0)

iris_dataset=load_iris()

# 查看数据集对象的结构
iris_dataset.keys()

# 查看数据
iris_dataset.data[0:4]
# 标签
iris_dataset.target[0:4]

# 标签名：
iris_dataset.target_names

# 查看散点图：
iris_df=pd.DataFrame(x_train,columns=iris_dataset.feature_names)
pd.plotting.scatter_matrix(iris_df,c=y_train,figsize=(15,15),marker='o',hist_kwds={'bins':20}
                    ,s=60,alpha=.8)