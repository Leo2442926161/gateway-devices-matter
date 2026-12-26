#include "MatterCatalog.h"
#include "MatterTemperature.h"

int main()
{
    using namespace devices::matter;
    for (const auto & type : kTypes)
    {
        if (type.name.empty() || DeviceName(type.id) != type.name)
        {
            return 1;
        }
    }
    return DeviceName(0x100) != "OnOffLight" || !DeviceName(0xffffffff).empty() ||
        Temperature(0x402, 0, -123) != -123 || Temperature(0x402, 0, std::nullopt) ||
        Temperature(0x402, 0, -32768) || Temperature(0x402, 1, 1) || Temperature(6, 0, 1);
}
