// Optional rebuild of tender.bin from the ship of the live theatre.
import {makeShip} from './ship.mjs'
import fs from 'node:fs'
const output=[]
for(const o of makeShip().children.slice(0,4)){
  const g=o.geometry, a=g.attributes.position, c=g.attributes.color, F=g.index.array
  if(c.count!==a.count) throw Error(o.name)
  output.push(Buffer.from(new Uint32Array([a.count,F.length]).buffer),Buffer.from(a.array.buffer),Buffer.from(c.array.buffer),Buffer.from(new Uint32Array(F).buffer))
}
fs.writeFileSync('tender.bin',Buffer.concat(output))
