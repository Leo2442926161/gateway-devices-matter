#pragma once

#include <cstdint>
#include <string_view>

namespace devices::matter {
struct DeviceType
{
    uint32_t id;
    std::string_view name;
};

inline constexpr DeviceType kTypes[] = {
#include "DeviceTypes.inc"
};

inline constexpr std::string_view DeviceName(uint32_t id)
{
    for (auto type : kTypes)
    {
        if (type.id == id)
        {
            return type.name;
        }
    }
    return {};
}
} // namespace devices::matter
