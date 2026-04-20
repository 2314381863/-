# 开发一个教务管理系统，在该系统中可以维护和管理学员的成绩信息，具体需求如下：
# 1．添加学生信息：根据提示录入学生姓名、语文、数学、英语成绩，录入完成保存到系统中。
# 2，修改学生信息：要求输入要修改的学生姓名，然后再提示输入语文、数学、英语成绩，输入完成后修改学员信息。
# 3.删除学生信息：要求输入要删除的学生姓名，根据姓名删除学生信息。
# 4．查询学生信息：要求输入要查询的学生姓名，根据姓名查询学生信息并输出。
# 5.列出所有学生：遍历所有学生信息并输出。
# 6，统计班级成绩：统计班级语文、数学、英语成绩的最高分、最低分、平均分，以及语文、数学、英语最高分和最低分的学
# 员姓名。
# 7．退出系统。
# 教务管理系统 - 学生成绩管理
# 定义学生列表，存储所有学生信息，每个学生是一个字典
students = []


def print_menu():
    """打印系统主菜单"""
    print("\n" + "=" * 30)
    print("      教务管理系统")
    print("=" * 30)
    print("1. 添加学生信息")
    print("2. 修改学生信息")
    print("3. 删除学生信息")
    print("4. 查询学生信息")
    print("5. 列出所有学生")
    print("6. 统计班级成绩")
    print("7. 退出系统")
    print("=" * 30)


def add_student():
    """添加学生信息"""
    name = input("请输入学生姓名: ").strip()
    # 检查姓名是否已存在
    for stu in students:
        if stu["name"] == name:
            print(f"错误：学生 {name} 已存在！")
            return

    try:
        chinese = float(input("请输入语文成绩: "))
        math = float(input("请输入数学成绩: "))
        english = float(input("请输入英语成绩: "))
    except ValueError:
        print("错误：成绩必须是数字！")
        return

    # 验证成绩范围（0-100）
    if not (0 <= chinese <= 100 and 0 <= math <= 100 and 0 <= english <= 100):
        print("错误：成绩必须在0-100之间！")
        return

    # 添加学生到列表
    student = {
        "name": name,
        "chinese": chinese,
        "math": math,
        "english": english
    }
    students.append(student)
    print(f"学生 {name} 信息添加成功！")


def find_student_by_name(name):
    """根据姓名查找学生，返回学生对象或None"""
    for stu in students:
        if stu["name"] == name:
            return stu
    return None


def modify_student():
    """修改学生信息"""
    if not students:
        print("系统中暂无学生信息！")
        return

    name = input("请输入要修改的学生姓名: ").strip()
    student = find_student_by_name(name)
    if not student:
        print(f"错误：未找到学生 {name}！")
        return

    try:
        chinese = float(input(f"请输入新的语文成绩（原成绩：{student['chinese']}）: "))
        math = float(input(f"请输入新的数学成绩（原成绩：{student['math']}）: "))
        english = float(input(f"请输入新的英语成绩（原成绩：{student['english']}）: "))
    except ValueError:
        print("错误：成绩必须是数字！")
        return

    if not (0 <= chinese <= 100 and 0 <= math <= 100 and 0 <= english <= 100):
        print("错误：成绩必须在0-100之间！")
        return

    # 更新学生信息
    student["chinese"] = chinese
    student["math"] = math
    student["english"] = english
    print(f"学生 {name} 信息修改成功！")


def delete_student():
    """删除学生信息"""
    if not students:
        print("系统中暂无学生信息！")
        return

    name = input("请输入要删除的学生姓名: ").strip()
    student = find_student_by_name(name)
    if not student:
        print(f"错误：未找到学生 {name}！")
        return

    # 确认删除
    confirm = input(f"确认删除学生 {name} 的信息吗？(y/n): ").strip().lower()
    if confirm == "y":
        students.remove(student)
        print(f"学生 {name} 信息删除成功！")
    else:
        print("取消删除操作。")


def query_student():
    """查询学生信息"""
    if not students:
        print("系统中暂无学生信息！")
        return

    name = input("请输入要查询的学生姓名: ").strip()
    student = find_student_by_name(name)
    if not student:
        print(f"错误：未找到学生 {name}！")
        return

    # 打印学生信息
    print("\n" + "-" * 30)
    print(f"学生姓名: {student['name']}")
    print(f"语文成绩: {student['chinese']:.1f}")
    print(f"数学成绩: {student['math']:.1f}")
    print(f"英语成绩: {student['english']:.1f}")
    print(f"总分: {student['chinese'] + student['math'] + student['english']:.1f}")
    print(f"平均分: {(student['chinese'] + student['math'] + student['english']) / 3:.1f}")
    print("-" * 30)


def list_all_students():
    """列出所有学生信息"""
    if not students:
        print("系统中暂无学生信息！")
        return

    print("\n" + "=" * 60)
    print(f"{'姓名':<10}{'语文':<8}{'数学':<8}{'英语':<8}{'总分':<8}{'平均分':<8}")
    print("-" * 60)
    for stu in students:
        total = stu["chinese"] + stu["math"] + stu["english"]
        avg = total / 3
        print(
            f"{stu['name']:<10}{stu['chinese']:<8.1f}{stu['math']:<8.1f}{stu['english']:<8.1f}{total:<8.1f}{avg:<8.1f}")
    print("=" * 60)
    print(f"共 {len(students)} 名学生")


def statistics_class():
    """统计班级成绩"""
    if not students:
        print("系统中暂无学生信息，无法统计！")
        return

    # 提取各科成绩
    chinese_scores = [stu["chinese"] for stu in students]
    math_scores = [stu["math"] for stu in students]
    english_scores = [stu["english"] for stu in students]

    # 统计语文
    chinese_max = max(chinese_scores)
    chinese_min = min(chinese_scores)
    chinese_avg = sum(chinese_scores) / len(chinese_scores)
    chinese_max_stu = [stu["name"] for stu in students if stu["chinese"] == chinese_max]
    chinese_min_stu = [stu["name"] for stu in students if stu["chinese"] == chinese_min]

    # 统计数学
    math_max = max(math_scores)
    math_min = min(math_scores)
    math_avg = sum(math_scores) / len(math_scores)
    math_max_stu = [stu["name"] for stu in students if stu["math"] == math_max]
    math_min_stu = [stu["name"] for stu in students if stu["math"] == math_min]

    # 统计英语
    english_max = max(english_scores)
    english_min = min(english_scores)
    english_avg = sum(english_scores) / len(english_scores)
    english_max_stu = [stu["name"] for stu in students if stu["english"] == english_max]
    english_min_stu = [stu["name"] for stu in students if stu["english"] == english_min]

    # 打印统计结果
    print("\n" + "=" * 60)
    print("              班级成绩统计")
    print("=" * 60)

    print("\n【语文成绩统计】")
    print(f"最高分: {chinese_max:.1f} (学生: {', '.join(chinese_max_stu)})")
    print(f"最低分: {chinese_min:.1f} (学生: {', '.join(chinese_min_stu)})")
    print(f"平均分: {chinese_avg:.1f}")

    print("\n【数学成绩统计】")
    print(f"最高分: {math_max:.1f} (学生: {', '.join(math_max_stu)})")
    print(f"最低分: {math_min:.1f} (学生: {', '.join(math_min_stu)})")
    print(f"平均分: {math_avg:.1f}")

    print("\n【英语成绩统计】")
    print(f"最高分: {english_max:.1f} (学生: {', '.join(english_max_stu)})")
    print(f"最低分: {english_min:.1f} (学生: {', '.join(english_min_stu)})")
    print(f"平均分: {english_avg:.1f}")

    print("=" * 60)


def main():
    """主函数，程序入口"""
    print("欢迎使用教务管理系统！")
    while True:
        print_menu()
        try:
            choice = int(input("请输入您的选择(1-7): "))
        except ValueError:
            print("错误：请输入有效的数字！")
            continue

        if choice == 1:
            add_student()
        elif choice == 2:
            modify_student()
        elif choice == 3:
            delete_student()
        elif choice == 4:
            query_student()
        elif choice == 5:
            list_all_students()
        elif choice == 6:
            statistics_class()
        elif choice == 7:
            print("感谢使用教务管理系统，再见！")
            break
        else:
            print("错误：请输入1-7之间的数字！")


# 启动程序
if __name__ == "__main__":
    main()


