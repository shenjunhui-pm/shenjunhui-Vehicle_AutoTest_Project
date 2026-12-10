# 🚗 Vehicle AutoTest Framework (车载车身域自动化测试框架)

本项目是一个基于 Python 的虚拟车载 CAN 总线仿真与自动化测试框架。由于缺乏实车硬件台架，项目采用 `python-can` 库在本地搭建虚拟总线环境，旨在验证底层通信逻辑并实践**分层自动化测试架构**。

## 🛠️ 技术栈
- **语言**：Python 3.9+
- **核心库**：`python-can` (总线通信)、`pytest` (测试框架)
- **测试模式**：数据驱动测试（DDT）、模块化封装

## 📁 项目架构
项目采用高内聚、低耦合的分层设计，便于后续扩展新的测试模块（如雨刮、门窗等）。

```text
Vehicle_AutoTest_Framework/
│
├── common/                 # 公共组件层
│   ├── __init__.py
│   └── can_utils.py        # 封装 CAN 总线的连接、报文发送与模拟接收
│
├── testcases/              # 测试用例层（按业务模块拆分）
│   ├── __init__.py
│   ├── test_headlight.py   # 自动大灯模块测试用例
│   └── test_trunk.py       # 后备箱控制模块测试用例
│
├── config.py               # 全局配置（报文 ID、信号值定义）
├── run_all.py              # 自动化测试执行入口
└── README.md
```

## 🚀 快速开始

```bash
git clone https://github.com/shenjunhui-pm/shenjunhui-Vehicle_AutoTest_Project.git
cd shenjunhui-Vehicle_AutoTest_Project
pip install -r requirements.txt
python run_all.py
```

> `config.py` 中 `INTERFACE = 'virtual'` 使用 python-can 的虚拟总线，无需实车或硬件台架即可运行全部用例。
