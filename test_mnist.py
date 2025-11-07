# 在VSCode中新建一个测试文件 test_mnist.py
from dataset.mnist import load_mnist
# 这会自动下载MNIST数据集
(x_train, t_train), (x_test, t_test) = load_mnist(normalize=True, flatten=False, one_hot_label=True)
print(f"训练数据形状: {x_train.shape}")
print(f"测试数据形状: {x_test.shape}")