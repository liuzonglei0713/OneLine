.. 示例项目 documentation master file

欢迎来到示例项目文档！
================================

这是一个演示如何使用 Sphinx 从 Python 代码注释自动生成文档的示例项目。

项目包含了两个主要模块：

* **calculator** - 提供基本的数学计算功能
* **string_utils** - 提供字符串处理工具

快速开始
--------

安装依赖::

   pip install sphinx sphinx-rtd-theme

生成文档::

   cd docs
   make html

查看文档::

   打开 docs/build/html/index.html


模块文档
========

.. toctree::
   :maxdepth: 2
   :caption: API 文档:

   modules
   user_guide 
   安装说明/index
   数据说明/index
   模块列表/index
   热点模型/index
   开发案例/index
   
calculator 模块
---------------

.. automodule:: calculator
   :members:
   :undoc-members:
   :show-inheritance:


string_utils 模块
-----------------

.. automodule:: string_utils
   :members:
   :undoc-members:
   :show-inheritance:


索引和表格
==================

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`
