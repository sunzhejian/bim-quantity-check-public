# BIM工程量清单质检

合成工程量清单编号、数量及单位核查，按单位统计不混加。

## 公开版范围
这是对应私有项目 ShijiazhuangBIM-TrackE-Upgrade 的独立公开教学实现（clean-room demo），而非原仓库完整复制或脱敏历史；原仓库不包含于此。

不包含真实建筑、图纸、Revit模型、参赛者、预算或项目资料，不代替专业工程算量或设计审查。

## 运行
Python 3.10+，仅标准库，默认离线。

    python tool.py
    python cli.py examples/input.json
    python -m unittest -v

示例和测试均为合成数据；演示输出不代表真实实测结果。函数可在授权本地数据上独立调用。

## 许可与数据
本仓库公开展示原创演示代码，未另行授予商业再分发许可。不要上传真实凭据、身份或客户数据。
