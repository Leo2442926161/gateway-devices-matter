# Matter device types and attributes

## Query the type inventory

```sh
python3 tools/find.py devices 0x100
python3 tools/find.py clusters OnOff
python3 -B tests/catalog.py
```

In catalog/types.json, kind separates devices from clusters. The inventory includes 91 numbered device types, 135 numbered clusters and 7 abstract entries. Use MatterCatalog.h and devices::matter::DeviceName(id) to resolve a numeric type. Unknown IDs return an empty string. Confirm supported attributes on each endpoint. See NOTICE for attribution.

## Build and replay

Use CMake 3.16 or later, a C++17 compiler and Python 3.11 or later. Run these commands at the repository root.

```sh
cmake -S . -B build/all
cmake --build build/all
(cd build/all && ctest --output-on-failure)
python3 -B tests/test_samples.py
```

Run `python3 -B tools/watch.py example.temperature` to rebuild and replay synthetic cases after each edit. Stop with Ctrl+C. Omit the ID to exercise every sample. To compile a single sample once, configure a separate build with `-DDEVICE_SAMPLE=example.temperature`.

The build exports `samples/Display.json`. Resolve the profile ID to field indices. Divide the confirmed integer by `reportDivisor` and append the unit. Show missing readings as unavailable. The current decoders expose state only. They have no request encoder, so refresh, setting and action controls stay disabled.

## Temperature example

Include `MatterTemperature.h` and call `devices::matter::Temperature(cluster, attribute, value)`. The result is an optional integer in hundredths of a degree Celsius. An empty result means no reading.

Use cluster 0x0402 and attribute 0. Supply an optional int16_t after decoding the attribute. Reject null, values below -27315 and unrelated paths. The replay fixture represents a non-null value with two little-endian bytes. The bytes 83 FF give -125. Do not pass a TLV envelope.

The `devices_matter` interface target provides the headers. The standalone build also produces `samples_matter` and the replay executable. See the [single-file adapter](devices/example/temperature.cpp), [contribution guide](CONTRIBUTING.md), [AI instructions](AGENTS.md) and [release checks](docs/github.md).
