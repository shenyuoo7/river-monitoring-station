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
- [接口、输入格式与示例](project-extensions/river-monitoring-station/IMPLEMENTATION.md)

## 开源组件与许可

EnviroDIY Mayfly 提供记录仪硬件和传感器示例程序。 [EnviroDIY Mayfly 固定版本](https://github.com/EnviroDIY/EnviroDIY_Mayfly_Logger/tree/88b434182fcbb3217dd84b5f9127a65274a43600) · [构建文档](README.upstream.md) · [许可说明](LICENSE.md) · [硬件许可](LICENSE.cern_ohl_v_1_2.md)
