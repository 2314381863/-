# 函数-不定长参数(位置参数*args-->元组）
#需求：根据传入的这批数据，计算这批数据的最小值，最大值，平均值
# def calc_data(*args):
#     """
#     传入数字返回最值和平均值
#     :param args: 不定长位置参数
#     :return: 最大值,最小值,平均值
#     """  11
#     max_data = max(args)
#     min_data = min(args)
#     avg_data = sum(args) / len(args)
#     return max_data, min_data, round(avg_data,1)
#
#
# print(calc_data(1,2,3,4,5,6,7,8,9,10))

def calc_data(*args,**kwargs):
    """

    传入数字返回最值和平均值
    :param args: 不定长位置参数
    :param kwargs: 不定长关键字参数
    :return: 最大值,最小值,平均值
    :round: 平均值保留几位小数
    :print:是否输出结果
    """
    max_data = max(args)
    min_data = min(args)
    avg_data = sum(args) / len(args)
    if kwargs.get("round") is not None:
        avg_data = round(avg_data, kwargs['round'])

    if kwargs.get("print"):
        return max_data, min_data, avg_data

print(calc_data(1,2,3,4,5,6,7,8,9,10,122,132,179,round = 6,print = True))




