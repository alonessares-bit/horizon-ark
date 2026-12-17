// Evening transfer, tender 17. Units in metres. +X bow, +Y zenith.
// Hull, panniers, ribs and pressure bells are all solids. No external maps.
import * as T from 'three'
const V=T.Vector3, TAU=2*Math.PI, PI=Math.PI
let cache
function build(){
 let state=0x178a2f
 const rand=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return state/4294967296}
 const tint=(c,k)=>new T.Color(c).multiplyScalar(k)
 const mix=(a,b,t)=>a+(b-a)*t
 const bone=0xd9d3bd,pearl=0xb4b6ae,dust=0x827e70,ochre=0xac5a37,brass=0xa47e4c,
   ice=0xc5dae0,navy=0x283338,black=0x11181b,gasket=0x0c1215,steel=0x525d5f,iron=0x384143,glass=0x112331
 const portLight=new T.Color(1,.57,.23).multiplyScalar(1.7),blue=new T.Color(.35,.8,1).multiplyScalar(1.3)
 const bucket=()=>({position:[],color:[],uv:[],indices:[]})
 const paint=bucket(),mach=bucket(),light=bucket(),blink=bucket(),haze=bucket()
 function poly(mat,c,...pts){
   c=c.isColor?c:new T.Color(c)
   const n=mat.position.length/3
   for(let p of pts){
      mat.position.push(...p);mat.color.push(c.r,c.g,c.b)
      mat.uv.push((p[0]+p[2]*.36+p[1]*.24)/5.4,(p[1]+p[2]*.86-p[0]*.12)/5.4)
   }
   mat.indices.push(n,n+1,n+2)
   if(pts.length===4)mat.indices.push(n,n+2,n+3)
 }
 function bridge(m,c,a,b,amp=0,caps=true){
   const len=a.length
   for(let i=0;i<len;i++){
     let j=(i+1)%len
     poly(m,amp?tint(c,1+amp*(rand()-.5)):c,a[i],b[i],b[j],a[j])
   }
   if(caps)for(let i=1;i<len-1;i++){
     poly(m,c,a[0],a[i],a[i+1]);poly(m,c,b[0],b[i+1],b[i])
   }
 }
 function section([x,y,h,w,r=.28,s=0],z=0){
   let yh=Math.min(h,w)*r
   return [[h-yh,w],[h,w-yh],[h,-w+yh],[h-yh,-w],[-h+yh,-w],[-h,-w+yh],[-h,w-yh],[-h+yh,w]].map(([a,b])=>[x+s*a/h,y+a,z+b])
 }
 function hull(m,c,z,...rows){
   const rings=rows.map(row=>section(row,z))
   for(let i=1;i<rings.length;i++)bridge(m,c,rings[i-1],rings[i],.13,false)
   for(let [a,u] of [[rings[0],1],[rings.at(-1),-1]])for(let i=1;i<a.length-1;i++)poly(m,c,a[0],a[i+(u<0)],a[i+(u>0)])
 }
 function box(m,c,x,y,z,l,h,w){
   let a=x-l/2,b=x+l/2,f=y-h/2,g=y+h/2,r=z-w/2,s=z+w/2
   bridge(m,c,[[a,f,s],[a,g,s],[a,g,r],[a,f,r]],[[b,f,s],[b,g,s],[b,g,r],[b,f,r]])
 }
 function beam(m,c,a,b,d,w=d){
   const v=new V(...b).sub(new V(...a)).normalize()
   const u=new V(Math.abs(v.z)<.9?0:1,0,Math.abs(v.z)<.9?1:0)
   const t=new V().crossVectors(u,v).normalize()
   u.crossVectors(v,t).normalize()
   const ring=P=>[[1,1],[1,-1],[-1,-1],[-1,1]].map(([i,j])=>new V(...P).addScaledVector(u,i*d/2).addScaledVector(t,j*w/2).toArray())
   bridge(m,c,ring(a),ring(b))
 }
 function tube(m,c,z,y,x1,x2,r1,r2=r1,N=32,cap=true,phase=.5){
   const ring=(x,r)=>Array.from({length:N},(_,i)=>[x,y+r*Math.sin(TAU*(i+phase)/N),z+r*Math.cos(TAU*(i+phase)/N)])
   bridge(m,c,ring(x1,r1),ring(x2,r2),.16,cap)
 }
 function shroud(m,c,z,y,steps,count,gap=.03,drop=.12,start=0,stop=TAU){
   for(let i=0;i<count;i++){
    let a=start+(stop-start)*(i+gap/2)/count,b=start+(stop-start)*(i+1-gap/2)/count
    let cc=tint(c,rand()*.22+.88)
    for(let k=0;k<steps.length-1;k++){
      const ring=([x,r])=>[[a,r],[b,r],[b,r-drop],[a,r-drop]].map(([t,q])=>[x,y+q*Math.sin(t),z+q*Math.cos(t)])
      bridge(m,cc,ring(steps[k]),ring(steps[k+1]))
    }
   }
 }
 function row(x,y,z,n,d,dy,w,h,depth,p=.4){
    for(let i=0;i<n;i++){
      let on=rand()<p
      box(on?light:mach,on?tint(rand()<.78?portLight:blue,rand()*.8+.24):glass,x+d*i,y+dy*i,z,w,h,depth)
    }
 }
 // Repeating service cabinets, dark technical breaks and layered stringers
 function city(x1,x2,y,z,s,n,h=.64){
    let d=(x2-x1)/n
    for(let i=0;i<n;i++){
      let x=x1+(i+.5)*d
      box(mach,[steel,iron,navy,black,dust][Math.floor(rand()*5)],x,y,z+s*.1,d*(.3+rand()*.68),h*(.43+rand()*.53),.05+rand()*.53)
      if(rand()<.2)box(light,tint(portLight,.45),x,y+h*.23,z+s*.36,d*.24,.065,.05)
    }
    for(let j of [-1,1]) box(mach,steel,(x1+x2)/2,y+j*h*.49,z+s*.13,x2-x1,.058,.1)
 }
 // Freight spine. The two sides have their own narrow inspection galleries.
 hull(mach,iron,0,[-40,1.1,2.4,4.3],[-33,1.3,3.6,6],[-23,1.9,3.25,5.9],[24,1.9,3.25,5.9],[32,0,5,7])
 hull(mach,navy,0,[-33,-1.5,2,3],[-28,-1.5,3.45,4.5],[21,-1.5,3.45,4.5],[30,-1,3,5])
 for(let s of [1,-1]){
    box(mach,black,-2,3,s*5.9,46,2,1.3)
    box(paint,pearl,-2,4.12,s*6.44,45.4,.33,.64)
    box(paint,dust,-2,2.24,s*6.44,45.4,.27,.64)
    city(-24,19,2.94,s*6.38,s,43,1.24)
    row(-21,3.78,s*6.535,51,.78,0,.52,.11,.04,.62)
    for(let j=0;j<11;j++){
       let x=j*4-21
       for(let q of [-1,1])beam(mach,dust,[x,2.3,s*6.7],[x+q*1.85,4.04,s*6.7],.26,.22)
    }
    for(let j=0;j<4;j++){
       let x=j*10-15
       hull(paint,tint(bone,.85+rand()*.12),s*3.3,[x-4.94,5.5,.56,3.23],[x-3.4,5.84,.94,3.23],[x+4.8,5.84,.94,3.23])
       for(let i=0;i<13;i++)box(mach,navy,x-3.3+i*.35,6.78,s*3.04,.18,.04,3.45)
       box(paint,ochre,x+3.45,6.783,s*2.85,.68,.045,5.12)
    }
 }
 // Independent sealed cargo cassettes, latched under the bridge.
 for(let j=0;j<4;j++){
    let x=-15.2+j*9.65
    const face=j===1?ochre:[pearl,bone,dust,bone][j]
    hull(mach,black,0,[x-4.78,-2.1,4.45,7.36,.42],[x+4.78,-2.1,4.45,7.36,.42])
    hull(paint,tint(face,.82),0,[x-4.49,-2.17,4.65,7.62,.45],[x+4.49,-2.17,4.65,7.62,.45])
    for(let u of [-1,1]){
       for(let k=0;k<4;k++){
         let x0=x-3.3+2.2*k
         box(paint,tint(face,.80+rand()*.2),x0,-2.29,u*7.668,2.13,4.97,.19)
         box(mach,iron,x0,-.28,u*7.778,1.49,.27,.09)
         for(let o=0;o<3;o++)box(paint,steel,x0-.6+o*.6,-.28,u*7.832,.06,.31,.06)
         box(mach,navy,x0,-4.43,u*7.782,1.91,.19,.12)
         if(k===2)box(paint,j===1?bone:ochre,x0,-1.09,u*7.807,1.25,.35,.04)
         box(paint,tint(face,.69+rand()*.3),x0,-6.86,u*2.32,2.1,.16,4.58)
         for(let l=0;l<4;l++)box(mach,iron,x0-.63+l*.4,-6.96,u*3.01,.125,.08,2.23)
       }
       for(let q of [-1,1]){
         let X=x+q*3.95
         box(mach,iron,X,-2.12,u*7.86,.52,5.87,.43)
         beam(paint,dust,[X,.15,u*7.81],[X,2.37,u*6.31],.42,.59)
         beam(paint,dust,[X,-4.67,u*7.85],[X,-6.88,u*5.64],.51,.6)
         box(mach,navy,X,-6.96,u*2.82,.55,.5,5.7)
         for(let v of [-1,1])box(paint,pearl,X,-2.25+v*1.69,u*8.06,.69,.47,.31)
       }
       box(mach,black,x,-2,u*7.81,6.93,.09,.055)
       box(mach,iron,x,-3.15,u*7.81,6.93,.09,.055)
       // Linkage plates over each module
       box(mach,steel,x,2.0,u*6.9,2.4,.85,.7)
       box(light,tint(blue,.76),x,1.99,u*7.26,1.37,.099,.023)
    }
 }
 // Long-range leading tug. Cambered prow with sunshade and ribbon windows.
 hull(mach,iron,0,[17,1.35,2.8,4,.5],[21,.5,6.3,8.15,.51],[35,.23,5.94,7.5,.42],[45,.11,3.6,5.75,.57],[49.63,.07,1.6,3,.54])
 hull(mach,black,0,[18.1,1.7,1.6,6,.38],[21,1.78,1.95,8.23,.31],[34,1.8,1.68,7.82,.31],[46,1.51,1.24,6.19,.37],[49.3,1.22,.72,3.89,.37])
 hull(paint,bone,0,[18.95,4.42,1.34,7.92,.56],[23,5.48,2.36,8.5,.55],[33.45,5.11,1.98,8.15,.5],[45.5,4.09,1.47,6.55,.75],[49.36,3.14,1.07,4.48,.8],[50,2.72,.56,3.68,.91])
 hull(paint,pearl,0,[19,-2.1,2.14,7.27,.5],[22.4,-3.34,3.65,8.56,.62],[37.8,-2.84,3.1,7.61,.55],[46.5,-1.55,1.84,6.39,.52],[49.9,-.42,.65,3.43,.5])
 hull(mach,navy,0,[20,-4.6,1.2,4.6,.46],[25,-5.64,2.24,5.39,.45],[37,-5.13,1.44,5.22,.42],[45,-2.38,.61,3.6,.35])
 hull(paint,bone,0,[23.4,-6.56,.54,3.26],[26.1,-7.5,.77,4.34],[34,-7.17,.78,4.14],[40,-4.52,.55,3.53])
 // Flared wheelhouse roof
 hull(mach,black,0,[21,7.2,.88,5.55],[25,7.8,1.56,6.18],[30.25,7.5,1.57,5.65],[32.5,7.28,.6,4])
 hull(paint,pearl,0,[20,9.63,.31,5.52],[23,9.99,.64,6.59],[30.36,9.6,.57,6.25],[32.97,8.66,.47,5.21])
 hull(paint,bone,0,[21.34,10.31,.23,4.4],[23.3,10.65,.41,4.5],[26.6,10.51,.36,4.48])
 for(let s of [-1,1]){
    for(let i=0;i<11;i++){
       let f=i/10,x=24.7+5.48*f
       box(i%3!==1?light:mach,i%3!==1?tint(portLight,.74+rand()*.42):glass,x,8.49-.28*f,s*(6.23-.57*f),.44,.53,.19)
    }
    beam(mach,black,[23.45,10.9,s*2.19],[22.97,13.88,s*2.19],.068,.07)
    box(blink,s===1?0xff3121:0x55ffcf,22.97,13.88,s*2.19,.235,.179,.18)
    for(let i=0;i<38;i++) {
       let x=20.86+i*.734,f=Math.min(1,Math.max(0,(x-21)/13)),g=Math.max(0,(x-34)/12)
       let z=8.26-.41*f-1.63*Math.min(1,g)-Math.max(0,x-46)*.69
       let lit=rand()<.67
       box(lit?light:mach,lit?tint(portLight,.36+rand()*.93):steel,x,2.37-.47*g,s*z,.56,.38,.22)
       if(i%3===0)box(mach,iron,x,1.65,s*(z+.06),.11,2.47-.49*g,.27)
    }
    for(let i=0;i<7;i++){
      let x=21.5+i*2.16
      box(mach,black,x,1.19,s*(8.33-.068*i),1.84,.51,.23)
      box(rand()<.73?light:mach,tint(blue,.46),x,1.2,s*(8.48-.068*i),1.26,.12,.11)
    }
    for(let i=0;i<9;i++){
       let x=22.6+i*1.7,z=8.57-(x-22.4)*.062
       beam(paint,i===2?ochre:tint(bone,.96+.18*rand()),[x,-.2,s*z],[x-.61,-4.84,s*(z-.06)],.23,1.58)
       beam(mach,steel,[x-.61,-4.84,s*z],[x-1.11,-6.24,s*(z-1.47)],.21,1.59)
       beam(mach,iron,[x-.61,-4.84,s*z],[x-1.11,-6.24,s*(z-1.47)],1.31,.48)
    }
    // Optical strips and low seams
    for(let a of [0,1]){
      let y=1.45+a*.38
      beam(a===1?light:mach,a===1?blue:glass,[45.95,y,s*6.28],[49.25,y-.38,s*3.94],.16,.12)
    }
    beam(mach,black,[35.92,-.49,s*7.8],[46.3,-.5,s*6.46],.13,.16)
    for(let i=0;i<20;i++){
      let x=36.42+i*.39
      box(mach,iron,x,-1.15,s*(7.88-.139*(x-36)),.18,1.01,.18)
    }
    beam(mach,brass,[24.35,4.6,s*8.49],[33.2,4.53,s*8.21],.08,.22)
    for(let i=0;i<19;i++)box(mach,navy,24+i*.38,5.3,s*(8.48-i*.012),.17,.62,.24)
    beam(mach,navy,[33.4,3.63,s*8.22],[45.5,3.26,s*6.62],.092,.29)
    beam(paint,ochre,[34.1,4,s*8.17],[44.4,3.69,s*6.82],.12,.26)
    // Upswept outriggers, dark underside and navigation beacons
    for(let i=0;i<3;i++){
      const cut=i*.4
      beam(i===2?mach:paint,[pearl,bone,iron][i],[26+cut,-2.89,s*7.9],[20.24+cut,-1.23,s*14.41],2.79-i*.21,.59)
    }
    hull(paint,bone,s*14.12,[16,-1.32,.43,.42],[18.42,-1.23,1.03,.88],[23.72,-1.14,.57,.61],[25,-1.07,.22,.32])
    box(mach,navy,20.62,-1.01,s*14.94,3.03,.57,.23)
    box(blink,s===1?0xff5b35:0x66ffd2,20.62,-.98,s*15.06,1.81,.17,.12)
    for(let i=0;i<6;i++)box(mach,iron,27+i*1.19,-8.31+i*.06,s*2.67,.93,.12,2.26)
    row(27,-8.39,s*2.56,6,1.18,.06,.62,.082,1.6,.39)
 }

 // Engineering bay, load-bearing saddle and radiators
 hull(mach,navy,0,[-47.25,.1,3.7,4.1,.49],[-40,.73,6.81,8.31,.59],[-30,.56,7.61,8.51,.62],[-18,1.18,5.17,6.36,.71])
 hull(paint,pearl,0,[-43.3,4.1,.91,4.21],[-36.55,6.61,1.96,6.21],[-27.17,6.93,1.89,5.54],[-19.5,5.88,1.01,4.36])
 hull(mach,black,0,[-42,-4,.92,5.94],[-36.5,-6.07,1.04,6.45],[-24.45,-5.03,1.33,5.95],[-19,-2.41,.87,5])
 for(let i=0;i<11;i++){
   let x=-36+i*.69
   box(mach,black,x,8.86+(x+36)*.027,0,.54,.21,8.6)
   box(mach,steel,x,8.91+(x+36)*.027,0,.24,.31,8.41)
 }
 for(let s of [-1,1]){
   let z=s*10.16,y=-.42
   hull(mach,iron,s*7.23,[-39,0,3,3.86],[-33,.5,4.3,4.5],[-22,1.3,4,3.4],[-16,.2,1.2,2])
   for(let i=0;i<3;i++){
     beam(mach,iron,[-37+i*3.68,5.4,s*4.93],[-39+i*3.68,1.19,s*10],2.2,1.54)
     beam(paint,pearl,[-37+i*3.68,5.7,s*5.4],[-39+i*3.68,1.53,s*10],1.76,1.48)
   }
   // Sweep-back supports for heat exchange vanes.
   for(let i=0;i<8;i++){
     let x=-36.7+i*1.09,tip=-44.52+i*1.71,yo=11.69-i*.23
     beam(mach,i===1||i===6?brass:iron,[x,5.39,s*4.51],[tip,yo,s*6.28],.47,.94)
     beam(paint,i===1||i===6?ochre:dust,[x+.7,5.82,s*4.82],[tip+.29,yo,s*6.54],.22,.72)
   }
   beam(paint,pearl,[-45.14,11.78,s*6.38],[-31.61,9.96,s*6.38],.79,.54)
   beam(paint,pearl,[-37.99,7.36,s*5.79],[-44.59,11.67,s*6.39],.76,.69)
   box(blink,0xff2103,-44.7,12.14,s*6.38,.51,.35,.22)
   city(-33,-22,6.8,s*5.89,s,15,.92)
   // Outboard ion drive. Recessed ceramic petal rings, striped heat sinks.
   tube(mach,black,z,y,-49,-39,3.64,4.28,40,false)
   tube(mach,iron,z,y,-39,-24,4.5,4.75)
   tube(mach,iron,z,y,-24,-16.86,4.76,2.7)
   shroud(mach,steel,z,y,[[-49.82,4.17],[-48,4.33],[-44.89,3.65]],36,.12,.35)
   shroud(mach,dust,z,y,[[-49.23,4.32],[-48.43,4.46]],36,.46,.34)
   tube(mach,black,z,y,-50,-49.55,4.19,4.08,40,false)
   tube(mach,steel,z,y,-50,-46,3.97,3.18,40,false)
   tube(light,blue,z,y,-49.86,-49.47,3.88,3.8,40,false)
   tube(light,tint(blue,2),z,y,-49.13,-48.8,3.77,3.69,40,false)
   tube(light,new T.Color(.36,.67,.91),z,y,-48.5,-48.35,3.62)
   tube(light,tint(blue,.32),z,y,-48.94,-48.68,2.51)
   tube(light,new T.Color(2.7,2.56,2.4),z,y,-49.13,-49,2.19)
   for(let i=0;i<6;i++){
     const x=-44.87+i*.81
     tube(mach,i===2?brass:steel,z,y,x,x+.4,4.06+.055*i)
     tube(mach,navy,z,y,x+.4,x+.66,4.235+.055*i)
   }
   shroud(paint,bone,z,y,[[-40.3,4.65],[-36.2,5.38],[-33.61,5.34]],28,.031,.26)
   shroud(paint,ochre,z,y,[[-33.42,5.31],[-31.94,5.29]],28,.038,.29)
   shroud(mach,navy,z,y,[[-31.83,5.31],[-29.1,5.24]],70,.28,.6)
   shroud(paint,bone,z,y,[[-28.95,5.25],[-23.41,5.17],[-19.14,4.17],[-16.4,2.99]],28,.021,.34)
   shroud(paint,dust,z,y,[[-16.32,2.96],[-15.92,2.65]],28,.032,.23)
   tube(mach,navy,z,y,-17.21,-16.2,2.95,2.77,28)
   tube(mach,black,z,y,-16.4,-16.13,2.69,2.6,28)
   for(let i=0;i<7;i++){
     let yy=(i-3)*.58
     box(mach,steel,-16,yy+y,z,.28,.2,4.35*Math.sqrt(1-Math.pow(yy/2.55,2)))
   }
   for(let i of [1,-1]){
     const yy=y+i*1.41
     beam(mach,iron,[-37,yy,s*15.3],[-22,yy,s*15.17],.28,.28)
     beam(mach,brass,[-37,yy+.27,s*15.31],[-22,yy+.27,s*15.18],.12,.12)
   }
   // Forward engine housing identification panel.
   let side=s*15.32
   box(mach,navy,-25.79,-.4,side,4.1,2.41,.29)
   let rect=(x,y0,l,h)=>box(paint,bone,-25.82+x*s,-.38+y0,s*15.478,l,h,.028)
   rect(-.94,0,.37,1.78);rect(-1.11,.62,.54,.27)
   rect(.61,.73,1.28,.3)
   beam(paint,bone,[-25.82+1.1*s,.26,s*15.478],[-25.82+.4*s,-1.24,s*15.478],.038,.32)
   for(let j=0;j<4;j++)box(light,j===0?blue:portLight,-38.39+j*.57,-.42,s*(14.98+j*.097),.43,.18,.23)
   // Forward recovery pod with recessed sling
   hull(mach,black,s*4,[-42.2,-4.75,.87,.98],[-36,-6.71,1.31,1.62],[-25,-6.6,1.33,1.31],[-22,-5.49,.41,.45])
   row(-34.42,-8,s*4,11,.67,0,.32,.09,.93,.71)
   for(let j=0;j<3;j++)box(paint,pearl,-36+j*4.13,-7.72,s*4,.53,.8,2.38)
   tube(haze,0xffffff,z,y,-58.72,-49.87,5.4,5.4,32)
 }

 // Keel. Ribbed couplings fit the individual freight cassettes, not a single strip.
 box(mach,iron,-.3,-6.86,0,54.4,.7,4.34)
 for(let s of [-1,1]){
   for(let k=0;k<4;k++){
     let x=-15.2+k*9.65
     for(let i=0;i<6;i++){
       let xp=x-3.06+i*1.24
       box(mach,i===2?steel:navy,xp,-7.28,s*1.59,1.074,.49,1.48)
       box(mach,black,xp,-7.54,s*1.56,.72,.075,.99)
       for(let j=-1;j<2;j++)box(mach,dust,xp+j*.221,-7.63,s*1.59,.081,.12,.84)
     }
     for(let r of [-1,1]){
       box(paint,pearl,x+4.11*r,-7.29,s*1.07,.46,.58,2.22)
       box(light,tint(blue,.29),x+4.11*r,-7.62,s*1.13,.19,.105,.69)
     }
     box(mach,black,x,-6.96,s*4.88,5,.33,.81)
     for(let i=0;i<6;i++)box(mach,i===0?brass:steel,x-2.04+i*.8,-7.15,s*4.88,.64,.11,.69)
     row(x-2,-7.23,s*4.88,6,.8,0,.43,.05,.26,.44)
     for(let i=0;i<2;i++){
       beam(mach,iron,[x-1.64+i*2.82,-6.83,s*5.61],[x+.22+i*2.82,-4.91,s*7.58],.26,.68)
     }
   }
   // Primary bus and stepped condenser at the aft joint
   tube(mach,dust,s*.82,-7.46,-27.5,24.3,.23,.23,12)
   tube(mach,brass,s*.25,-7.49,-27.9,24.7,.14,.14,10)
   hull(mach,iron,s*1.63,[-42.51,-5.61,.58,1.59],[-36.22,-7.25,1.12,1.43],[-24.07,-7.08,.98,1.53],[-19.3,-6.43,.69,1.51])
   for(let i=0;i<13;i++){
      let x=-36+i*.86
      box(mach,i===2||i===9?brass:steel,x,-8.31+i*.018,s*1.03,.41,.51,1.93)
      box(mach,black,x,-8.59+i*.018,s*1.16,.22,.11,1.28)
   }
   hull(paint,dust,s*2.84,[-38.9,-6.99,.46,.64],[-35.72,-7.98,.83,.57],[-27,-7.9,.67,.57],[-22,-7.12,.45,.64])
   for(let j=0;j<5;j++){
      box(paint,ochre,-34.61+j*1.36,-8.83+j*.038,s*2.87,.37,.12,1.08)
   }
   // Under-bow transfer hatch and hydraulic cradle
   hull(mach,navy,s*1.71,[20,-6.85,.42,1.24],[24.8,-7.83,.63,1.93],[36,-7.73,.72,1.93],[39,-5.81,.51,1.24])
   box(mach,glass,30.14,-8.51,s*1.97,8.4,.18,3.26)
   for(let i=0;i<8;i++){
     let x=26.68+i*.98
     box(mach,i===0||i===7?brass:steel,x,-8.69,s*2.09,.76,.23,2.34)
     box(mach,black,x,-8.831,s*2.27,.59,.084,1.86)
     if(i%3===0)box(light,tint(portLight,.67),x,-8.91,s*2.28,.32,.09,1.42)
     for(let j=0;j<2;j++)box(mach,steel,x-.22+j*.45,-8.93,s*2.26,.063,.12,1.87)
   }
   beam(mach,steel,[35.8,-8.24,s*.49],[45.2,-3.53,s*.68],.56,.56)
   beam(mach,brass,[35.4,-8.36,s*1.18],[44.99,-3.36,s*1.67],.11,.26)
   for(let i=0;i<11;i++){
     let x=36+i*.81
     box(mach,i===2?ochre:navy,x,-7.93+i*.395,s*2.39,.43,.75,2.2)
   }
   // Narrow running light on the lower truss, belly ballast.
   row(24.5,-7.16,s*4.37,15,.88,.055,.23,.14,.18,.46)
   beam(mach,navy,[23,-7.28,s*4.28],[37.6,-6.4,s*4.52],.64,.26)
   hull(paint,dust,s*4.4,[37,-5.71,.21,.47],[42.31,-3.98,.42,.63],[45.4,-2.57,.23,.42])
   // Chevron inserts continue the industrial deck over the pilothouse
   for(let i=0;i<8;i++){
      let x=34+i*1.35,h=7.14-i*.181
      box(paint,tint(pearl,1.08),x,h,s*4.38,1.19,.166,2.99)
      box(mach,navy,x,h+.094,s*4.46,.83,.096,1.88)
      for(let j=0;j<3;j++)box(mach,dust,x-.26+j*.26,h+.15,s*4.43,.11,.067,1.95)
   }
   beam(paint,ochre,[34,7.19,s*.8],[45.9,5.69,s*.83],.39,.13)
   for(let i=0;i<9;i++)box(mach,navy,25+i*.68,10.95-i*.017,s*2.11,.44,.11,2.68)
 }

 // Four high-current interconnects on the lower spine
 for(let z of [-1.4,-.5,.5,1.4])tube(mach,brass,z,-6.99,-27,26,.23,.23,10)
 hull(mach,steel,0,[-47,.18,4.11,4.09,.56],[-42,.5,5.78,5.91,.58],[-29,1.1,5.6,5.51,.54])
 for(let z of [-2.1,2.1])for(let y of [-1.88,2.08]){
    tube(mach,black,z,y,-49.33,-46.4,1.71,1.91,20,false)
    tube(mach,steel,z,y,-49.71,-49.33,1.73,1.71,20,false)
    tube(mach,navy,z,y,-49.71,-48.3,1.62,1.3,20,false)
    tube(light,tint(portLight,.52),z,y,-49.11,-48.82,1.5,1.5,20)
    tube(light,tint(ice,1.24),z,y,-49.32,-49.15,1.1,1.1,20)
 }

 // Service lift, boarding ladders and emergency markers. Readable from below.
 for(let s of [1,-1]){
   // Pendulum mount bearing the two ceramic stabiliser bodies
   beam(mach,iron,[23.4,-3.43,s*7.52],[19.13,-1.49,s*14.11],1.41,1.16)
   for(let i=0;i<6;i++){
      let x=18.99+i*.5
      box(mach,black,x,-2.01,s*14.14,.31,.17,.59)
   }
   box(light,tint(portLight,.74),22.62,-1.68,s*14.03,1.05,.12,.33)
   for(let i=0;i<4;i++){
      let x=-15.2+i*9.65
      for(let j of [-1,1]){
         let o=x+j*3.13
         box(paint,iron,o,-3.84,s*7.853,.51,.79,.12)
         for(let k=0;k<3;k++) box(paint,j===-1?bone:brass,o,-3.69-k*.125,s*7.928,.36,.053,.046)
         let p=x+j*4.56
         box(mach,iron,p,-1.83,s*7.64,.28,4.09,.24)
         for(let k=0;k<6;k++)box(mach,k===0?brass:dust,p,-.24-k*.64,s*7.79,.27,.14,.15)
      }
      box(mach,black,x-.14,-.99,s*7.801,2.29,.57,.16)
      for(let q=0;q<6;q++)box(paint,q===0?brass:pearl,x-1.09+q*.36,-.953,s*7.899,.18,.29,.12)
   }
   // Heat exchanger panels, welded to the circumference of each drive
   const z=s*10.16,y=-.42
   const onRing=(x,a,r)=>[x,y+Math.sin(a)*r,z+Math.cos(a)*r*s]
   for(let a of [-2.04,-1.45,-1.13,-.71,-.43,.43,.75,1.13,1.45]){
      let k=Math.abs(a)
      beam(mach,k===.43?brass:iron,onRing(-36.14,a,5.38),onRing(-23.65,a,5.24),.18,.13)
      if(k<.69)continue
      for(let i=0;i<7;i++){
         let t=-28.31+i*.677
         let r=5.24-i*.008
         beam(mach,i===5?steel:navy,onRing(t,a,r),onRing(t,a+.166,r),.37,.25)
      }
      for(let i=0;i<3;i++){
         let t=-36.1+i*.74
         beam(mach,i===0?ochre:steel,onRing(t,a,5.38),onRing(t,a+.08,5.38),.25,.19)
      }
   }
   for(let i=0;i<27;i++){
     let th=TAU*(i+.5)/27
     beam(mach,i%5===0?brass:iron,onRing(-44.87,th,4.35),onRing(-40.63,th,4.64),.17,.26)
   }
   // Engine-room loading lamps and docking buffer
   for(let i=0;i<4;i++){
      let x=-35.67+i*2.8
      beam(mach,navy,[x,-4.16,s*10.8],[x+1.7,-6.66,s*5.01],.57,1.41)
      beam(mach,dust,[x,-4.51,s*10.8],[x+1.7,-6.92,s*5.01],.36,.76)
      box(light,tint(blue,.62),x+1.2,-6.72,s*6.2,.71,.24,.21)
   }
   hull(mach,navy,s*5.25,[-42,-5.85,.31,.63],[-37.26,-7.11,.79,.95],[-29,-7.02,.76,.91],[-24,-6.17,.41,.74])
   for(let i=0;i<5;i++)box(mach,i===3?ochre:dust,-37+i*1.93,-7.82,s*5.34,.86,.23,1.54)
   beam(mach,steel,[-23.81,-5.13,s*9.8],[-17.68,-3.17,s*9.8],.32,.14)
   for(let x of [-34,-28,-25]){
      box(paint,pearl,x,-5.31,s*10.22,1.52,.64,1.64)
      box(mach,black,x,-5.68,s*10.24,1.3,.31,1.42)
      row(x-.39,-5.852,s*10.26,3,.39,0,.21,.11,.82,.8)
   }
   // Access mast housings and main deck seams.
   for(let i=0;i<9;i++){
      let x=21.33+i*1.7,z=8.67-(x-22)*.062
      box(mach,navy,x+.85,-1.07,s*z,.74,.54,.084)
      box(paint,pearl,x+.85,-1.07,s*(z+.06),.33,.31,.074)
      box(paint,i%3===1?ochre:dust,x+.46,-3.69,s*z,.95,.25,.15)
   }
   for(let i=0;i<12;i++){
      let x=35.04+i*.78,z=s*(8.01-.128*(x-35))
      box(mach,i===1?ochre:dust,x,4.91-i*.052,z,.27,.77,.37)
   }
   beam(mach,navy,[22.3,7.52,s*6.4],[32.33,6.97,s*6.56],.19,.16)
   beam(mach,navy,[33.3,6.88,s*6.32],[44.3,5.51,s*5.47],.21,.18)
   box(mach,navy,21.11,9.51,s*5.04,.66,.43,1.69)
   for(let i=0;i<4;i++)box(mach,dust,20.91+i*.28,9.89,s*4.92,.13,.68,1.33)
 }
 // A shared grime field drives albedo, abrasion and roughness across every material.
 const n=256,albedo=new Uint8Array(n*n*4),relief=new Uint8Array(n*n*4)
 let f=new Float32Array(n*n)
 for(let d of [8,16,32,64,128,256]){
   let values=Float32Array.from({length:d*d},()=>rand()-.5)
   for(let i=0;i<n*n;i++){
      let a=(i%n)*d/n,b=Math.floor(i/n)*d/n,u=Math.floor(a),v=Math.floor(b),q=(u+1)%d,r=(v+1)%d
      f[i]+=mix(mix(values[v*d+u],values[v*d+q],a-u),mix(values[r*d+u],values[r*d+q],a-u),b-v)
   }
 }
 for(let i=0;i<n*n;i++){
    let seam=((i%n)%128===0||Math.floor(i/n)%64===0)?1:0
    let k=i%n;if((k%128===5||k%128===123)&&Math.floor(i/n)%21<2)seam=.9
    let l=T.MathUtils.clamp(235+f[i]*16-seam*79,0,255)
    albedo.set([l,l,l,255],i*4)
    relief.set([T.MathUtils.clamp(122+f[i]*23-seam*55,0,255),T.MathUtils.clamp(186-f[i]*31+seam*17,0,255),100,255],i*4)
 }
 function tex(data,srgb=false){
   const tex=new T.DataTexture(data,n,n)
   if(srgb)tex.colorSpace=T.SRGBColorSpace
   tex.wrapS=tex.wrapT=T.RepeatWrapping
   tex.generateMipmaps=true;tex.minFilter=T.LinearMipMapLinearFilter;tex.magFilter=T.LinearFilter
   tex.anisotropy=4;tex.needsUpdate=true;return tex
 }
 const map=tex(albedo,true),micro=tex(relief)
 let bundle=[]
 function part(data,kind,mat){
   const geom=new T.BufferGeometry()
   for(let [attr,size] of [['position',3],['color',3],['uv',2]])geom.setAttribute(attr,new T.Float32BufferAttribute(data[attr],size))
   geom.setIndex(data.indices);geom.computeVertexNormals();geom.computeBoundingSphere()
   bundle.push([kind,geom,mat])
 }
 const surface=(roughness,metalness)=>new T.MeshStandardMaterial({map,bumpMap:micro,bumpScale:.017,roughnessMap:micro,roughness,metalness,vertexColors:true,side:T.DoubleSide})
 part(paint,'Porcelain panels',surface(.83,.14))
 part(mach,'Drive train',surface(.74,.48))
 part(light,'Cabins',new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide}))
 part(blink,'Beacons',new T.MeshBasicMaterial({vertexColors:true}))
 part(haze,'Ion diffusion',new T.ShaderMaterial({
   transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:{power:{value:1.}},
   vertexShader:`
     #include <common>
     #include <logdepthbuf_pars_vertex>
     varying vec3 worldEye,localPos;
     void main(){
       localPos=position;
       worldEye=(inverse(modelMatrix)*vec4(cameraPosition,1.)).xyz;
       gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);
       #include <logdepthbuf_vertex>
     }`,
   fragmentShader:`
     #include <logdepthbuf_pars_fragment>
     varying vec3 localPos,worldEye;
     uniform float power;
     void main(){
       #include <logdepthbuf_fragment>
       vec3 p=localPos-vec3(-49.87,-.42,sign(localPos.z)*10.16);
       vec3 d=normalize(localPos-worldEye);
       float u=dot(p.yz,d.yz),v=dot(d.yz,d.yz);
       float radial=(sqrt(max(0.,u*u-v*(dot(p.yz,p.yz)-29.16)))-u)/max(.00001,v);
       float l=min(radial,(d.x>=0.?-p.x:8.85+p.x)/max(.00001,abs(d.x)));
       float stepLength=clamp(l,0.,15.)/12.;
       vec2 lum=vec2(0.);
       for(int i=0;i<12;i++){
          vec3 q=p+d*((float(i)+.5)*stepLength);
          float x=clamp(-q.x/8.85,0.,1.);
          float rr=dot(q.yz,q.yz);
          float a=1.-x;
          float b=max(0.,1.-rr/29.16);
          float core=exp(-rr/(1.+4.*a*a));
          float halo=b*b*exp(-rr*.053);
          lum+=vec2(core*a*a,halo*a*a*a)*stepLength;
       }
       gl_FragColor=vec4(power*(lum.x*vec3(.067,.123,.15)+lum.y*vec3(.019,.03,.039)),1.);
     }`
 }))
 return bundle
}
export function makeShip(){
 cache??=build()
 const g=new T.Group()
 g.name='Transfer 17'
 const parts=cache.map(([kind,geo,mat],i)=>{
   const m=new T.Mesh(geo,i>=3?mat.clone():mat)
   m.name=kind
   if(i<2)m.castShadow=m.receiveShadow=true
   g.add(m);return m
 })
 g.userData.update=t=>{
   const e=((t*1.31)%2.85+2.85)%2.85
   parts[3].material.color.setScalar(.15+4.9*(Math.exp(-e*22)+Math.exp(-Math.abs(e-.24)*29)))
   parts[4].material.uniforms.power.value=1.02+.04*Math.sin(28.33*t)+.05*Math.sin(17.55*t)
 }
 return g
}
