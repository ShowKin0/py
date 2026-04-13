import numpy as np
a_list = [
    [[1, 1, 1, 1],[1, 1, 1, 1],[1, 1, 1, 1]],
    [[1, 1, 1, 1],[1, 1, 1, 1],[1, 1, 1, 1]]
    ]

a_np1 = np.array(a_list)
print(a_np1)
print(type(a_np1))
print(type(a_np1[0][0][0]))

a_np2 = np.ones(shape=[2,3,4])
print(a_np2)
print(type(a_np2))
print(type(a_np2[0][0][0]))
a_np3 = a_np2.astype(np.int32)  # 转换为int32类型
print(type(a_np3[0][0][0]))

empty = np.empty([2,3,4])
print(empty)
print(empty.ndim)
print(empty.shape)
print(empty.size)
