# list列表的定义和操作
# s = ["A","B","C","D","G","F","6"]
# print(s[2])
#
# for i in s:   #遍历列表
#     print(i)
# del s[3]
# print(s)

# # 列表的切片 s[初始序号:终止序号:步长]
# # a = s[0:5:1]
# a = s[:-3]
# print(a)
'''
s = [23,45,12,42,10,22,89,91]
# append():在列表最后插入元素
s.append(100)
print(s)

# insert(index,object):在指定序号前插入元素
s.insert(1,44)
print(s)

# remove() 移除第一个匹配到的值
s.remove(44)
print(s)

# pop() 删除指定序号的元素
s.pop(0)
print(s)

# sort() 对列表进行排序
s.sort()
print(s)

# reverse() 对列表进行反转
s.reverse()
print(s)
'''

# 输入10个数字,进行排序,并且输出最值和平均数
'''
num_list = []
for i in range(10):
    num = int(input("请输入数字:"))
    num_list.append(num)
print("您输入的列表为:",num_list)

num_list.sort()
print("排序后的列表为:",num_list)

min = min(num_list)
max = max(num_list)
print(f"最小值为{min},最大值为{max},平均值为{sum(num_list)/len(num_list)}")
'''

# num_list1 = [1,2,3,4,5,6,7,8]
# num_list2 = [9,10,11,7,13,14,3,16]
# 1.合并的列表的三种方法
# for num in num_list2:
#     num_list1.append(num)
# print(num_list1)

# 解包合并
# new_list = [*num_list1, *num_list2]
# print(new_list)

# 直接相加合并
# new_list =num_list1+num_list2
# print(new_list)

# 去除合并后的重复元素
# New_list = []
# for num in new_list:
#     if num not in New_list:
#         New_list.append(num)
# print(New_list)

#案例3：生成1-20的平方列表。
# 1.传统方法 range(1,21)
num_list = []
for i in range(1,21):
    num_list.append(i**2)
print(num_list)
# 2.列表推导式,按照一定规则生成一个列表,语法格式[要插入的值 for i in 列表/序列]
num_list1 = [i**2 for i in range(1,21)]
print(num_list1)
#案例4：从一个数字列表中提取所有偶数，并计算其平方，组成一个新的列表。

# 3.列表推导式,按照一定规则生成一个列表,语法格式[要插入的值 for i in 列表/序列 if 条件]
num_list2 = [12,14,15,19,20,24,28,29]
new_list = [i**2 for i in num_list2 if i % 2 == 0]
print(new_list)







































