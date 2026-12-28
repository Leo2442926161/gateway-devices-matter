// @value temperature "Temperature" centi_celsius
// @case "83ff" -125
// @case "0080" null
// @case "" null

#include "DeviceSamples.h"
#include "MatterTemperature.h"

namespace matter_samples::example::temperature {

std::optional<int32_t> Decode(std::string_view frame)
{
    if (frame.size() != 2)
    {
        return std::nullopt;
    }
    const int32_t raw = static_cast<uint8_t>(frame[0]) | (static_cast<uint8_t>(frame[1]) << 8);
    const int32_t value = raw >= 32768 ? raw - 65536 : raw;
    return devices::matter::Temperature(0x0402, 0, static_cast<int16_t>(value));
}

} // namespace matter_samples::example::temperature
