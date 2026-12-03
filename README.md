# Mayfly 水质监测站探头接线与通信诊断系统

将监测站原理图上的探头接线与 SDI-12 事务记录对应起来，从物理端口一直查到单次测量的返回值。按测量周期区分未应答、数据块断序和读数不全。

## 检查一次 SDI-12 探头测量

运行环境为 Python 3.11 或更高版本。

```sh
cd project-extensions/river-monitoring-station
python sdi12_capture.py demo.csv
python -B -m unittest discover -s . -v
```

合成回放中，第 2 秒的测量命令没有应答，第 5 秒发起的下一次测量在第 6 秒收齐三个值。另用错地址与缺读数样例验证了两类异常会分别报告。

## 实现与文档

- [查看核心源码 · sdi12_capture.py](project-extensions/river-monitoring-station/sdi12_capture.py)
- [电路设计](hardware) · [记录仪程序](examples) · [板卡资料](doc)
- [接口、输入格式与示例](project-extensions/river-monitoring-station/IMPLEMENTATION.md) · [Mayfly 板卡资料](README.upstream.md)
