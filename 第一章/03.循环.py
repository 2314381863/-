# while计算1到100间的所有偶数和
'''
total = 0
i = 1
while i<=100:
    if i % 2 == 0:
        total += i
        i += 1
    else:
        i += 1
print(f"1到100的偶数和为:{total}")'''

# for循环遍历
'''msg = input("输入要遍历的字符串")
for i in msg:
    print(f"元素:{i}")
else:
    print("遍历结束")'''
# 计算100到500之间3的倍数的数之和 range()
'''total = 0
for i in range(100,501):
    if i % 3 ==0:
        total += i
print(f"计算的和为:{total}")'''
# 输入长方形的长和宽,输出长方形
'''m = int(input("请输入长方形的长为:"))
n = int(input("请输入长方形的宽为:"))
for i in range(n):
    for j in range(m):
        print("*",end=" ")
    print()'''
# 打印99乘法表案例
'''for i in range(1,10):
    for j in range(1,i+1):
        print(f"{j}×{i}={i*j}",end="\t")
    print()'''
# 循环练习:
# 1.输入直角边边长,打印等腰直角三角形
'''n = int(input("请输入直角边的边长为:"))
for i in range(n):
    for j in range(i+1):
        print("⭐",end=" ")
    print()'''
# 2.输入数字,打印对应的数字金字塔
'''n = int(input("请输入数字:"))
for i in range(n):
    for j in range(i+1):
        print(f"{j+1}",end=" ")
    print()'''
# 3.打印国际象棋棋盘
'''for i in range(8):
    for j in range(8):
        if (i+j)%2 == 0:
            print("黑",end=" ")
        else:
            print("白",end=" ")
    print()'''
'''需求:根据输入的用户名密码执行登录操作，具体要求如下:
1. 正确的用户名和密码为admin/666888 、zhangsan/123456、taoge/888666
2.输入用户名和密码进行登录，直到登录成功，程
3.输入的用户名和密码不能为空!
如果登录失败，则继续输入用户名和密码进行登录
4.登录成功:输出"登录成功，进入B站首页~"
5.登录失败:输出"用户名或密码错误，请重新输入!" '''
'''admin_1 = "admin"
admin_2 = "zhangsan"
damin_3 = "taoge"
password_1 = "666888"
password_2 = "123456"
password_3 = "888666"
chance = 4

while chance >= 0:
        admin = input("请输入用户名:")
        password = input("请输入密码:")
        if not admin or not password:
            print("用户名或密码不能为空!")
            continue
        match admin :
            case "admin" if password == password_1:
                    print("登录成功,进入B站首页")
                    break
            case "zhangsan" if password == password_2:
                    print("登录成功,进入B站首页")
                    break
            case "taoge" if password == password_3:
                    print("登录成功,进入B站首页")
                    break
            case _:
                if chance > 0:
                    print(f"用户名或密码错误，请重新输入,您还有{chance}次机会")
                chance -= 1
print("用户名或密码错误,您的账户已被锁定!")'''






























