#pragma once

#include <cstdint>
#include <optional>

namespace devices::matter {

// Input is the SDK-decoded nullable MeasuredValue, in 0.01 degrees Celsius.
inline std::optional<int32_t> Temperature(uint32_t cluster, uint32_t attribute, std::optional<int16_t> value)
{
    if (cluster != 0x0402 || attribute != 0 || !value || *value < -27315)
    {
        return std::nullopt;
    }
    return *value;
}

} // namespace devices::matter
