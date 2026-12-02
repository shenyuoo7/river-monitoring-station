# Mayfly 水质监测站探头接线与通信诊断系统

将监测站原理图上的探头接线与 SDI-12 事务记录对应起来，从物理端口一直查到单次测量的返回值。按测量周期区分未应答、数据块断序和读数不全。

**[查看核心源码 · `sdi12_capture.py`](sdi12_capture.py)**

[test_portfolio.py](test_portfolio.py) · [demo.csv](demo.csv)

## 快速运行

在本仓库根目录运行。环境要求：Python 3.11 或更高版本。

```sh
python sdi12_capture.py demo.csv
python -B -m unittest discover -s . -v
```

样例包含故障记录，诊断命令返回 1 表示检出了样例中的异常。

## 验证范围

合成回放中，第 2 秒的测量命令没有应答，第 5 秒发起的下一次测量在第 6 秒收齐三个值。另用错地址与缺读数样例验证了两类异常会分别报告。

[输入格式、接口说明与更多用法](IMPLEMENTATION.md)

## 接口与来源

接口或数据格式参考 EnviroDIY_Mayfly_Logger。[来源与对应版本](UPSTREAM.md)
