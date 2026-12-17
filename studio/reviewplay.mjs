/** Test a fresh element with no browser media player auto-start or seek. Verify its stream timeline separately. */
const {chromium}=await import('playwright-core')
import {pathToFileURL} from 'node:url'
import {writeFile,mkdir} from 'node:fs/promises'
import {resolve,dirname} from 'node:path'
const dest=resolve(process.argv[3]??'../qa/playback.json')
await mkdir(dirname(dest),{recursive:true})
const browser=await chromium.launch({channel:'chrome',headless:true,args:['--disable-background-timer-throttling','--disable-renderer-backgrounding','--autoplay-policy=no-user-gesture-required']})
let out=[]
try {
 const page=await browser.newPage({viewport:{width:1920,height:1080}})
 await page.goto(pathToFileURL(resolve('player.html')).href,{waitUntil:'load'})
 const uri=pathToFileURL(resolve(process.argv[2]??'../delivery/Overlook.mp4')).href
 for(let sound of [false,true]){
  let state=await page.evaluate(async ({uri,sound})=>{
    const vid=document.createElement('video')
    document.body.innerHTML=''
    document.head.innerHTML=''
    document.body.style.margin=0
    vid.muted=!sound;vid.preload='auto';vid.width=1920;vid.height=1080
    const primed=new Promise((res,rej)=>{vid.oncanplaythrough=res;vid.onerror=()=>rej(Error(vid.error.message))})
    let ended=new Promise(res=>vid.onended=res)
    const timing=[]
    let cb
    const listen=(now,m)=>{
      timing.push(Math.round(m.mediaTime*24))
      cb=vid.requestVideoFrameCallback(listen)
    }
    cb=vid.requestVideoFrameCallback(listen)
    document.body.appendChild(vid);vid.src=uri
    await primed
    await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))
    const start=performance.now()
    await vid.play()
    const limit=ms=>new Promise((_,reject)=>setTimeout(()=>reject(Error('Decoder timeout')),ms))
    await Promise.race([ended,limit((vid.duration+20)*1000)])
    await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))
    const wall=(performance.now()-start)/1000
    vid.cancelVideoFrameCallback(cb)
    const q=vid.getVideoPlaybackQuality(),times=new Set(timing),missing=[]
    for(let k=0;k<Math.round(vid.duration*24);k++)if(!times.has(k))missing.push(k)
    const stats={sound,rate:vid.playbackRate,wall,duration:vid.duration,total:q.totalVideoFrames,dropped:q.droppedVideoFrames,decoded:vid.webkitDecodedFrameCount,callbacks:timing.length,missing}
    vid.removeAttribute('src');vid.load();vid.remove()
    return stats
  },{uri,sound})
  out.push(state)
  await writeFile(dest,JSON.stringify(out,null,2))
  console.log(state)
 }
}finally{await browser.close()}
