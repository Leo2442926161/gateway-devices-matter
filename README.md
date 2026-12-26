# Matter 公开设备目录

从 npm 公开包 @matter/model 0.18.2 生成。快照包含 91 个有编号的设备类型和 135 个有编号的 Cluster，另保留 Base 和 6 个无编号的抽象 Cluster。数据来源见 NOTICE。

```bash
python3 tools/find.py devices 0x100
python3 tools/find.py devices ContactSensor
python3 tools/find.py clusters OnOff
```

catalog/matter.json 提供设备类型、版本、需求树和 Cluster 的属性、命令、事件元数据。C++ 包含 MatterCatalog.h，遍历 Descriptor.DeviceTypeList 时对每个类型 ID 调用 `devices::matter::DeviceName(id)`，未知类型返回空字符串。设备可声明多个类型。结合 ServerList、FeatureMap 和 AttributeList 验证设备实际能力，不能把可选项当成已实现项。

MatterTemperature.h 提供温度属性适配示例。向 `devices::matter::Temperature(cluster, attribute, value)` 传入已解码的可空 int16 值。Cluster 0x0402、属性 0 返回百分之一摄氏度。其他路径、空值和越界值无结果。配网、会话、访问控制、订阅和 TLV 解码由调用方负责。

这里收录的是数据模型，不包含商品型号清单、厂商私有 Cluster 或全部命令实现。更新版本后在 Node.js 24 下执行以下命令并核对生成结果。

```bash
npm ci --ignore-scripts
npm run generate
git diff --stat
```

## 编译与测试

```bash
cmake -S . -B build
cmake --build build
ctest --test-dir build --output-on-failure
python3 tests/catalog.py
```

需要 CMake 3.16 及 C++17 编译器。使用 CMake 3.16 时可在 build 目录执行 ctest。作为子项目接入时链接接口目标 devices_matter。测试使用公开或合成样本。提交规则见 [贡献指南](CONTRIBUTING.md)。新增代码采用 Apache-2.0。

## GitHub Actions

合并前须通过 `CI gate`。请阅读[仓库保护、检查及发布流程](docs/github.md)。
