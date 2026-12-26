import {Matter} from "@matter/model";
import {readFileSync, writeFileSync} from "node:fs";

const version = JSON.parse(readFileSync("node_modules/@matter/model/package.json")).version;
const describe = m => ({id:m.id,name:m.name,type:m.type,conformance:String(m.conformance || "")});
function requirement(m) {
    return {...describe(m), element:m.element, children:m.children.map(requirement)};
}
const devices = Matter.deviceTypes.map(d=>({id:d.id,name:d.name,revision:d.revision,classification:d.classification,
    requirements:d.children.map(requirement)}));
const clusters = Matter.clusters.map(c=>({id:c.id,name:c.name,revision:c.revision,
    attributes:c.attributes.map(describe),commands:c.commands.map(describe),events:c.events.map(describe)}));
writeFileSync("catalog/matter.json", JSON.stringify({version, devices, clusters}, null, 1)+"\n");
const concrete = devices.filter(d=>Number.isInteger(d.id)).sort((a,b)=>a.id-b.id);
if (new Set(concrete.map(d=>d.id)).size !== concrete.length) throw Error("duplicate type");
writeFileSync("include/DeviceTypes.inc", concrete.map(d=>`{ ${d.id}u, "${d.name}" },\n`).join(""));
console.log("Matter", version, concrete.length, "device types", clusters.filter(c=>Number.isInteger(c.id)).length, "clusters");
