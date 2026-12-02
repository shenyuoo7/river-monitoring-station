# Mayfly 水质监测站探头接线与通信诊断系统

将监测站原理图上的探头接线与 SDI-12 事务记录对应起来，从物理端口一直查到单次测量的返回值。按测量周期区分未应答、数据块断序和读数不全。

## 系统源码

系统采用 [EnviroDIY_Mayfly_Logger](https://github.com/EnviroDIY/EnviroDIY_Mayfly_Logger/tree/88b434182fcbb3217dd84b5f9127a65274a43600) 的源码快照，点击下列目录或文件即可查看实现。

- [电路设计](hardware)
- [记录仪程序](examples)
- [板卡资料](doc)

[原工程构建与运行说明](README.upstream.md)

## 本仓库扩展

**[查看核心源码 · `sdi12_capture.py`](project-extensions/river-monitoring-station/sdi12_capture.py)**

[扩展说明、输入样例及运行步骤](project-extensions/river-monitoring-station/README.md)。运行其中命令前，将当前目录切换到 `project-extensions/river-monitoring-station`。

板级库或第三方依赖按原工程的 `.gitmodules` 固定版本，按构建说明初始化相应子模块。

