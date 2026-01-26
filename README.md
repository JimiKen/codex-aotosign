# Indonesia e-Meterai aotorobot 自动化工具

面向印尼 e-Meterai 业务流程的自动化工具，用于提升批量处理、稳定性与可追溯性。

## 主要特性
- 批量处理：支持批量任务输入与自动化执行。
- 稳定性增强：内置失败重试与异常处理逻辑（以实际实现为准）。
- 可配置：通过配置文件管理环境与运行参数。
- 结果记录：输出日志与错误截图，便于问题定位。

## 适用场景
- 需要重复执行 e-Meterai 相关流程的团队或个人。
- 对处理效率、准确率和一致性有要求的业务场景。

## 运行环境
- Windows 10/11
- Python 3.x（如使用源码运行）

## 快速开始

### 方式一：直接运行可执行文件
1. 双击 `autorobot.exe`。
2. 按界面或控制台提示完成配置与运行。

### 方式二：使用源码运行
```bash
python autorobot.py
```

## 配置说明
配置文件示例：
```properties
# config.properties
# 按实际字段填写
```

## 项目结构
```text
.
├─ autorobot.py
├─ autorobot.exe
├─ config.properties
├─ build/
└─ dist/
```

## 常见问题
- 运行报错：请先检查 `config.properties` 是否填写完整。
- 识别失败：可查看 `debug_canvas_original.png` 与 `debug_canvas_processed.png` 进行定位。

## 免责声明
本工具仅用于合法合规的业务场景。使用者应确保遵守当地法律法规及平台规则。
