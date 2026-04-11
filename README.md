# 🚀 接口自动化测试框架（pytest + requests）

## 📌 项目简介

本项目基于 Python 构建，使用 pytest + requests 实现接口自动化测试框架，具备企业级测试框架的核心能力，包括数据驱动、token 自动管理、多环境切换、日志记录及可视化测试报告等。

适用于接口测试学习、自动化测试实践以及面试项目展示。

---

## ⭐ 项目亮点

* 基于 pytest 构建自动化测试框架
* 封装 RequestUtil，实现 token 自动管理
* 使用 fixture 实现用例解耦
* 支持多环境切换（dev/test/prod）
* 封装日志与断言工具，提高可维护性
* 集成 Allure 实现可视化测试报告

---

## 🛠 技术栈

* Python 3.x
* pytest
* requests
* PyYAML
* logging

---

## 📂 项目结构

```
test_project/
├── common/                # 框架核心模块
│   ├── request_util.py    # 请求封装（自动携带token）
│   ├── logger.py          # 日志系统
│   └── config_util.py     # 配置读取（多环境）
│
├── utils/                 # 工具类
│   ├── yaml_util.py       # YAML读取
│   └── assert_util.py     # 断言封装
│
├── config/                # 配置文件
│   ├── config.yaml        # 当前环境
│   └── env.yaml           # 环境配置
│
├── data/                  # 测试数据
│   ├── login_case.yaml
│   └── create_booking.yaml
│
├── testcases/             # 测试用例
│   ├── test_login.py
│   └── test_booking.py
│
├── logs/                  # 日志文件
├── conftest.py            # pytest fixture（登录态管理）
├── pytest.ini             # pytest配置
├── requirements.txt       # 依赖
└── README.md
```

---

## ✨ 核心功能

### ✅ 1. 请求封装（RequestUtil）

* 统一接口调用入口
* 自动注入 token
* 自动日志记录

### ✅ 2. 登录态管理（fixture）

* 使用 pytest fixture 自动获取 token
* 全局共享，无需重复登录

### ✅ 3. 数据驱动（YAML）

* 测试数据与代码分离
* 支持参数化测试

### ✅ 4. 多环境切换

* 支持 dev / test / prod 环境
* 通过配置文件一键切换

### ✅ 5. 日志系统（logging）

* 控制台 + 文件双输出
* 记录请求与响应信息

### ✅ 6. 断言封装（AssertUtil）

* 统一断言逻辑
* 错误信息清晰


---

## 🚀 快速开始

### 1️⃣ 安装依赖

```bash
pip install -r requirements.txt
```

---

### 2️⃣ 运行测试

```bash
pytest
```

---

## 🔄 环境切换

修改配置文件：

```yaml
# config/config.yaml
env: dev
```

支持环境：

* dev（开发环境）
* test（测试环境）
* prod（生产环境）

---

## 📊 示例测试内容

### 登录接口测试

* 正确登录
* 错误密码
* 用户名错误
* 参数缺失

### 业务接口测试

* 创建订单
* 接口校验

---

## 🧠 设计思想

* **数据与代码分离**：使用 YAML 实现数据驱动
* **接口与用例解耦**：通过 RequestUtil 统一管理请求
* **登录态统一管理**：使用 fixture 实现 token 共享
* **模块职责清晰**：

  * common：框架核心能力
  * utils：通用工具函数

---

## 📎 适用人群

* 软件测试工程师（初级/进阶）
* 想学习接口自动化测试的开发者
* 准备面试自动化测试岗位的求职者


