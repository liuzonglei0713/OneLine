"""
计算器模块

这个模块提供基本的数学运算功能，包括加减乘除等。
"""


def add(a, b):
    """
    计算两个数的和
    
    :param a: 第一个数字
    :type a: int or float
    :param b: 第二个数字
    :type b: int or float
    :return: 两数之和
    :rtype: int or float
    
    Example:
        >>> add(1, 2)
        3
        >>> add(1.5, 2.5)
        4.0
    """
    return a + b


def subtract(a, b):
    """
    计算两个数的差
    
    Args:
        a (int or float): 被减数
        b (int or float): 减数
    
    Returns:
        int or float: 两数之差

    形状:
        (N, M)
    
    Performance:
        (N, M)
        
    Example:
        >>> subtract(5, 3)
        2
    """
    return a - b


def multiply(a, b):
    """
    计算两个数的积
    
    :param a: 第一个乘数
    :type a: int or float
    :param b: 第二个乘数
    :type b: int or float
    :return: 两数之积
    :rtype: int or float
    """
    return a * b


def divide(a, b):
    """
    计算两个数的商
    
    Args:
        a (int or float): 被除数
        b (int or float): 除数
    
    Returns:
        float: 两数之商
        
    Raises:
        ValueError: 当除数为0时抛出异常
        
    Example:
        >>> divide(10, 2)
        5.0
    """
    if b == 0:
        raise ValueError("除数不能为0")
    return a / b


class Calculator:
    """
    计算器类
    
    这是一个简单的计算器类，封装了基本的数学运算。
    
    Attributes:
        name (str): 计算器的名称
        history (list): 计算历史记录
    
    Example:
        >>> calc = Calculator("我的计算器")
        >>> calc.add(1, 2)
        3
        >>> calc.get_history()
        ['1 + 2 = 3']
    """
    
    def __init__(self, name="默认计算器"):
        """
        初始化计算器
        
        :param name: 计算器名称，默认为"默认计算器"
        :type name: str
        """
        self.name = name
        self.history = []
    
    def add(self, a, b):
        """
        使用计算器进行加法运算
        
        :param a: 第一个数
        :param b: 第二个数
        :return: 计算结果
        """
        result = add(a, b)
        self._record_history(f"{a} + {b} = {result}")
        return result
    
    def subtract(self, a, b):
        """
        使用计算器进行减法运算
        
        :param a: 被减数
        :param b: 减数
        :return: 计算结果
        """
        result = subtract(a, b)
        self._record_history(f"{a} - {b} = {result}")
        return result
    
    def _record_history(self, record):
        """
        记录计算历史（私有方法）
        
        :param record: 历史记录字符串
        """
        self.history.append(record)
    
    def get_history(self):
        """
        获取计算历史
        
        :return: 历史记录列表
        :rtype: list
        """
        return self.history.copy()
    
    def clear_history(self):
        """清空计算历史"""
        self.history.clear()
