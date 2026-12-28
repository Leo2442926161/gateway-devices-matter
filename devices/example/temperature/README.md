# Synthetic temperature fixture

Include `MatterTemperature.h` and call `devices::matter::Temperature(cluster, attribute, value)`. The result is an optional integer in hundredths of a degree Celsius. An empty result means no reading.

Use cluster 0x0402 and attribute 0. Supply an optional int16_t after decoding the attribute. Reject null, values below -27315 and unrelated paths. The replay fixture represents a non-null value with two little-endian bytes. The bytes 83 FF give -125. Do not pass a TLV envelope.
