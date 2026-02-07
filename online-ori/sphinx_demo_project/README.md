# Sphinx 文档生成示例项目

这是一个完整的示例项目，演示如何使用 Sphinx 从 Python 代码注释自动生成在线文档。

## 项目结构

```
sphinx_demo_project/
├── src/                    # 源代码目录
│   ├── __init__.py
│   ├── calculator.py       # 计算器模块
│   └── string_utils.py     # 字符串工具模块
├── docs/                   # 文档目录
│   ├── source/             # 文档源文件
│   │   ├── conf.py         # Sphinx 配置文件
│   │   ├── index.rst       # 主文档
│   │   ├── modules.rst     # 模块列表
│   │   ├── calculator.rst  # calculator 模块文档
│   │   └── string_utils.rst # string_utils 模块文档
│   ├── build/              # 生成的文档（HTML 等）
│   ├── Makefile            # Linux/Mac 构建文件
│   └── make.bat            # Windows 构建文件
└── README.md               # 本文件
```

## 使用步骤

### 1. 安装依赖

```bash
pip install sphinx sphinx-rtd-theme
```

### 2. 生成文档

**Linux/Mac:**
```bash
cd docs
make html
```

**Windows:**
```cmd
cd docs
make.bat html
```

### 3. 查看文档

生成的文档位于 `docs/build/html/index.html`，用浏览器打开即可查看。

```bash
# Linux/Mac
open docs/build/html/index.html

# Windows
start docs/build/html/index.html
```

### 4. 实时预览（可选）

安装 sphinx-autobuild 后可以实时预览：

```bash
pip install sphinx-autobuild
cd docs
sphinx-autobuild source build/html
```

然后访问 http://127.0.0.1:8000

## 注释格式说明

### reStructuredText 风格

```python
def my_function(param1, param2):
    """
    函数简短描述
    
    :param param1: 参数1的说明
    :type param1: str
    :param param2: 参数2的说明
    :type param2: int
    :return: 返回值说明
    :rtype: bool
    """
    pass
```

### Google 风格

```python
def my_function(param1, param2):
    """函数简短描述
    
    Args:
        param1 (str): 参数1的说明
        param2 (int): 参数2的说明
    
    Returns:
        bool: 返回值说明
    """
    pass
```

## 自定义配置

可以在 `docs/source/conf.py` 中：
- 修改主题：`html_theme = 'sphinx_rtd_theme'`
- 添加扩展：在 `extensions` 列表中添加
- 配置 autodoc 行为：修改 `autodoc_default_options`

## 常用命令

```bash
# 清理生成的文档
make clean

# 生成 HTML 文档
make html

# 生成 PDF 文档（需要安装 LaTeX）
make latexpdf

# 检查文档链接
make linkcheck
```

## 注意事项

1. **确保路径正确**：`conf.py` 中的 `sys.path.insert(0, ...)` 必须指向源代码目录
2. **必须使用 docstring**：只有三引号的文档字符串会被提取，普通注释 `#` 不会
3. **模块可导入**：代码必须能被正常导入，否则 autodoc 无法工作
4. **中文支持**：在 `conf.py` 中设置 `language = 'zh_CN'`

## 扩展功能

### 添加更多模块

1. 在 `src/` 下创建新的 Python 文件
2. 在 `docs/source/` 下创建对应的 `.rst` 文件
3. 在 `modules.rst` 中添加引用

### 更改主题

```python
# 安装主题
pip install sphinx-rtd-theme

# 在 conf.py 中修改
html_theme = 'sphinx_rtd_theme'
```

### 生成 API 文档（自动扫描）

```bash
cd docs
sphinx-apidoc -o source ../src
```

## 参考资源

- Sphinx 官方文档: https://www.sphinx-doc.org/
- reStructuredText 指南: https://www.sphinx-doc.org/en/master/usage/restructuredtext/basics.html
- autodoc 扩展: https://www.sphinx-doc.org/en/master/usage/extensions/autodoc.html
