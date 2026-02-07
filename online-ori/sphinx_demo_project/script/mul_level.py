myproject/
├── src/
│   ├── __init__.py
│   ├── core/                    # 核心模块
│   │   ├── __init__.py
│   │   ├── calculator.py
│   │   └── parser.py
│   ├── utils/                   # 工具模块
│   │   ├── __init__.py
│   │   ├── string_utils.py
│   │   └── file_utils.py
│   ├── models/                  # 数据模型
│   │   ├── __init__.py
│   │   ├── user.py
│   │   └── config.py
│   └── api/                     # API 接口
│       ├── __init__.py
│       ├── rest.py
│       └── graphql.py
└── docs/


cd docs
sphinx-apidoc -f -e -M -o source/ ../src/
```

**新增参数说明**：
- `-e` : **每个模块单独一个文件**（重要！）
- `-M` : **将模块文档放在模块同名目录中**

### 生成的文件结构
```
docs/source/
├── index.rst
├── modules.rst              # 总索引
├── core.rst                 # core 包索引
├── core.calculator.rst      # calculator 模块
├── core.parser.rst          # parser 模块
├── utils.rst                # utils 包索引
├── utils.string_utils.rst   # string_utils 模块
├── utils.file_utils.rst     # file_utils 模块
├── models.rst
├── models.user.rst
├── models.config.rst
├── api.rst
├── api.rest.rst
└── api.graphql.rst