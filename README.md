# 综合百货电商接口自动化测试框架（Pytest + Requests + YAML）

基于 **Pytest + Requests + YAML + Allure** 搭建的五层解耦接口自动化测试框架，覆盖「内部员工权限管理（单接口正反例）」与「电商购物下单支付（单接口 + 5 步全链路串联）」两大业务模块。

## 核心架构

```text
ecommerce-api-auto/
├── conf/                 # 配置层：动态路径、多环境 Host 与全局开关
├── common/               # 公共工具层：统一发包、YAML 读写、热加载函数、五合一断言、滚动日志、MySQL/钉钉封装
├── base/                 # 调度引擎层：单接口与多步业务流执行流水线、报告发号器、清理工具
├── data/                 # 全局前置登录配置
├── testcase/             # 用例层：极薄 Pytest 入口 + 两段式 YAML 用例（baseInfo + testCase）
├── conftest.py           # 全局会话前置清理与执行结果汇总钩子
├── pytest.ini            # Pytest 用例收集规则
├── environment.xml       # Allure 中文测试环境配置
└── run.py                # 一键执行与报告生成入口
```

## 核心特性

1. **五层解耦 + YAML 数据驱动**：采用 `baseInfo + testCase` 两段式 YAML 写法，`readyaml.py` 自动兼容单接口多组正反例与多接口串联业务流。
2. **动态关联与反射热加载**：支持 JSONPath / 正则自动提取响应写入 `extract.yaml`，发包前通过 `${函数名(参数)}` + `getattr(DebugTalk(), ...)` 反射实时计算 Token、订单号、时间戳与加密签名。
3. **五合一聚合断言**：支持 `contains` / `eq` / `ne` / `rv` / `db`（`pymysql`），基于 `all_flag` 汇总全部检查点后再统一判定。
4. **工程化可观测闭环**：5MB×7 滚动日志自动清理、`yield` 生成器保证 Allure 报告顺序与执行顺序一致、`pytest_terminal_summary` 钩子自动汇总并支持钉钉加签通知。

## 快速运行

1. 确认 `conf/config.ini` 中的环境配置（默认指向云端测试环境 `http://124.222.88.145`，如需切换本地服务可修改 `host`）并安装依赖：

```powershell
pip install -r requirements.txt
```

2. 执行全量接口自动化用例：

```powershell
pytest -v ./testcase
```

3. 生成并查看 Allure 可视化报告：

```powershell
pytest ./testcase --alluredir=./report/temp --clean-alluredir
Copy-Item .\environment.xml .\report\temp\
allure generate ./report/temp -o ./report/allure_html --clean
allure open ./report/allure_html
```
