# Playwright + Pytest 自动化测试框架

一个基于 **Python + Playwright + Pytest** 的全功能自动化测试框架，采用 Page Object 设计模式，支持 UI 自动化、接口测试、性能测试，集成 Allure 报告与 GitHub Actions CI/CD。

## 框架特性

- **Page Object Model**：页面操作与测试逻辑分离，可维护性强
- **数据驱动测试**：YAML 配置测试数据，参数化执行，新增用例无需改代码
- **多类型测试覆盖**：UI 自动化 + API 接口 + 页面性能，一个框架搞定
- **Allure 报告集成**：步骤级报告、失败截图、附件、严重等级标注
- **CI/CD 就绪**：GitHub Actions 流水线，push 即触发，分级执行（smoke → full）
- **失败自动截图**：测试失败时自动捕获全屏截图并附加到报告
- **灵活配置**：环境变量切换浏览器、headless模式、目标URL，无需改代码
- **并行执行**：支持 pytest-xdist 多进程并行，缩短回归时间

## 项目结构

```
playwright-pytest-framework/
├── config/                     # 配置层
│   ├── settings.py             # 全局配置（浏览器、超时、URL）
│   └── test_data/              # 数据驱动文件
│       ├── login_data.yaml     # 登录测试数据
│       └── api_data.yaml       # 接口测试数据
├── pages/                      # Page Object 层
│   ├── base_page.py            # 基础页面对象（通用操作封装）
│   ├── login_page.py           # 登录页
│   ├── home_page.py            # 首页/商品列表页
│   └── cart_page.py            # 购物车页
├── tests/                      # 测试用例层
│   ├── conftest.py             # 全局 fixtures（浏览器、截图）
│   ├── ui/                     # UI 自动化测试
│   │   ├── test_login.py       # 登录功能（数据驱动）
│   │   └── test_products.py    # 商品列表、排序、购物车
│   ├── api/                    # 接口测试
│   │   └── test_api_users.py   # CRUD 接口验证
│   └── performance/            # 性能测试
│       └── test_page_load.py   # 页面加载、资源数、TTFB
├── utils/                      # 工具层
│   ├── logger.py               # 日志（控制台+文件）
│   ├── data_loader.py          # YAML 数据加载器
│   └── screenshot.py           # 截图与 Allure 附件
├── .github/workflows/ci.yml    # GitHub Actions CI
├── pytest.ini                  # Pytest 配置与 markers
├── requirements.txt            # 依赖
├── Makefile                    # 常用命令快捷入口
└── README.md
```

## 快速开始

### 环境要求

- Python 3.9+
- pip

### 安装

```bash
# 克隆项目
git clone https://github.com/bingfeng288/playwright-pytest-framework.git
cd playwright-pytest-framework

# 安装依赖
pip install -r requirements.txt

# 安装浏览器
playwright install chromium
```

### 运行测试

```bash
# 运行全部测试
make test
# 或
pytest tests/ -v

# 仅运行冒烟测试
make smoke

# 仅运行 UI 测试
make ui

# 仅运行接口测试
make api

# 仅运行性能测试
make perf

# 并行执行 UI 测试（3进程）
make parallel

# 指定浏览器
BROWSER=firefox pytest tests/ui/ -v

# 有头模式（可视化调试）
HEADLESS=false pytest tests/ui/test_login.py -v
```

### 生成 Allure 报告

```bash
# 运行测试并生成结果
pytest tests/ --alluredir=allure-results

# 生成并打开 HTML 报告
make allure
```

## 设计思路

### 分层架构

```
┌─────────────────────────────────────────┐
│           Tests (测试用例层)              │  ← 只写断言和业务逻辑
├─────────────────────────────────────────┤
│         Pages (页面对象层)               │  ← 封装页面操作
├─────────────────────────────────────────┤
│          Utils (工具层)                  │  ← 日志、数据、截图
├─────────────────────────────────────────┤
│         Config (配置层)                  │  ← 环境、数据驱动
└─────────────────────────────────────────┘
```

### 核心设计原则

1. **单一职责**：每个 Page Object 只负责一个页面的操作
2. **数据与逻辑分离**：测试数据放 YAML，用例代码不硬编码
3. **失败可追溯**：自动截图 + 结构化日志 + Allure 步骤记录
4. **环境无关**：通过环境变量切换配置，CI 和本地行为一致
5. **渐进式扩展**：新增页面只需加一个 Page Object + 对应测试文件

## 测试覆盖

| 类型 | 覆盖内容 | 用例数 |
|------|----------|--------|
| UI - 登录 | 正常登录、错误密码、空字段、锁定账户、登出 | 8+ |
| UI - 商品 | 列表展示、排序（4种）、加购、购物车增删 | 10+ |
| API | GET/POST/PUT/DELETE、分页、404、响应时间 | 7 |
| 性能 | 页面加载时间、DOM Ready、资源数、TTFB | 4 |

## CI/CD 流水线

```
Push / PR
    │
    ├── Smoke Tests (快速验证核心路径)
    │       │
    │       ▼ (通过)
    ├── Full Regression (全量回归)
    │
    └── API Tests (独立并行)
```

- 冒烟测试失败 → 阻断后续流程
- 全量回归失败 → 上传截图 artifacts 供排查
- 所有测试结果生成 Allure 数据，可对接报告平台

## 扩展方向

- [ ] 集成 Playwright Trace Viewer（失败时自动录制操作轨迹）
- [ ] 加入 AI 辅助元素定位（基于大模型的智能 selector 推荐）
- [ ] 接入企业微信/钉钉通知（测试结果实时推送）
- [ ] 支持多环境配置（dev / staging / prod）
- [ ] 加入视觉回归测试（Playwright screenshot comparison）
- [ ] Docker 化运行环境

## 技术栈

Python · Playwright · Pytest · Allure · Requests · PyYAML · GitHub Actions · pytest-xdist

## License

MIT
