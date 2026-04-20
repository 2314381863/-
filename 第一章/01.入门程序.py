# 注解
print("hello world")
# # python是动态类型语言，一个变量可以存储不同类型的变量
# a,b=30,40
# print("三角形的斜边平方为:", a*a+b*b)
# num=18
# print(isinstance(num,int))
# name="韩思源"
# age=24
# pro="计算机技术"
# hobby="python，java"
# message="大家好，我是"+name+",年龄为"+str(age)+"岁，我的专业是"+pro+",我打算学习的编程语言是"+hobby+ "。"
# 占位符方法
# print("大家好，我是%s,年龄为%s岁，我的专业是%s,我打算学习的编程语言是%s。"%(name,age,pro,hobby))
# 第二种方法
# print(f"大家好,我是{name},年龄为{age}岁,我的专业是{pro},我打算学习的编程语言是{hobby}")
# name=input("请输入您的姓名:")
# age=input("请输入您的年龄:")
# print(f"您的姓名是{name},年龄为{age}")
# 银行取款小系统
# deposit=10000
# password=12306
# chance=2
# while chance>=0:
#      input_password=int(input("请输入密码:"))
#      if input_password==password:
#          a = int(input("请输入取款金额"))
#          deposit = deposit - a
#          print(f"您当前存款为{deposit}")
#          break
#      else:
#          print(f"您输入的密码错误,还可输入{chance}次")
#          chance=chance-1
# if chance==-1:
#     print("您的账户被锁定")

# and和or的例子
# a=float(input("请输入一个数字:"))
# #print("您的结果属于10到20之间:1",10<=a and a<=20)
# print("您输入的不在10到20之间", a<=10 or a>=20)

# 三角形if语句案例
# 1.接受三角形边长
# 2.判断三角形类型
'''a=int(input("请输入第一条的边长"))
b=int(input("请输入第二条的边长"))
c=int(input("请输入第三条的边长"))
if a+b>c and a+c>b and b+c>a:
    if a==b and b==c:
        print("构成等边三角形")
    elif a==b or b==c or a==c:
        print("构成等腰三角形")
    else:
        print("构成普通三角形")
else:
    print("不能构成三角形")'''
# 居民用电电费计算
'''ele_data=float(input("输入用户用电度数:"))
if ele_data<2880:
    print("电费为:",ele_data*0.4883)
elif 2880<=ele_data<=4880:
    print("电费为:",ele_data*0.5383)
else:
    print("电费为:",ele_data*0.7883)'''





















