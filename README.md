# Matter 设备类型与属性样例

catalog/types.json 按 kind 区分 device 和 cluster。包含 91 个有编号的设备类型、135 个有编号的 Cluster 和 7 个抽象条目。保留版本、需求树、属性、命令和事件。来源与许可见 NOTICE。

```bash
python3 tools/find.py devices 0x100
python3 tools/find.py clusters OnOff
python3 tests/catalog.py
```

包含 MatterCatalog.h 后调用 devices::matter::DeviceName(id) 查询名称。未知类型返回空字符串。设备可能声明多个类型，请通过实际端点确认可用属性。设备类型目录不代表具体商品已通过验证。

## 本地开发

准备 CMake 3.16+、Python 3.11+ 和 C++17 编译器。以下操作仅使用合成样本。

```bash
cmake -S . -B build/all
cmake --build build/all
(cd build/all && ctest --output-on-failure)
python3 -B tests/test_samples.py
python3 -B tools/watch.py example.temperature
```

最后一条命令在保存后自动重新编译选中的样例并回放测试，按 Ctrl+C 停止。省略 ID 可验证全部样例。一次性单例构建可在配置时加 -DDEVICE_SAMPLE=example.temperature。引入头文件接口目标 devices_matter 时无需运行样例工具。

从 [温度样例](devices/example/temperature/README.md) 开始。另见[贡献指南](CONTRIBUTING.md)和[检查与发布](docs/github.md)。
