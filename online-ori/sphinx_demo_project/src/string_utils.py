"""
字符串处理工具模块

提供常用的字符串处理功能。
"""


def reverse_string(text):
    """
    反转字符串
    
    Args:
        text (str): 要反转的字符串
    
    Returns:
        str: 反转后的字符串
        
    Example:
        >>> reverse_string("hello")
        'olleh'
    """
    return text[::-1]


def count_words(text):
    """
    统计字符串中的单词数量
    
    :param text: 输入文本
    :type text: str
    :return: 单词数量
    :rtype: int
    
    Note:
        使用空格分隔单词
    """
    return len(text.split())


def capitalize_words(text):
    """
    将文本中每个单词的首字母大写
    
    Args:
        text (str): 输入文本
    
    Returns:
        str: 处理后的文本
        
    Example:
        >>> capitalize_words("hello world")
        'Hello World'
    """
    return text.title()


class TextProcessor:
    """
    文本处理器类
    
    提供更高级的文本处理功能。
    
    Attributes:
        encoding (str): 文本编码方式
    """
    
    def __init__(self, encoding="utf-8"):
        """
        初始化文本处理器
        
        :param encoding: 编码方式，默认为 utf-8
        """
        self.encoding = encoding
    
    def process(self, text, operation="upper"):
        """
        处理文本
        
        Args:
            text (str): 要处理的文本
            operation (str): 操作类型，可选 'upper', 'lower', 'reverse'
        
        Returns:
            str: 处理后的文本
            
        Raises:
            ValueError: 当操作类型不支持时
        """
        if operation == "upper":
            return text.upper()
        elif operation == "lower":
            return text.lower()
        elif operation == "reverse":
            return reverse_string(text)
        else:
            raise ValueError(f"不支持的操作: {operation}")
