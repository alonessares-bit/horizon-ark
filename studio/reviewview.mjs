/** Automated gesture, local decode and view-frustum tests. Run from studio. */
import {pathToFileURL} from 'node:url'
import {resolve,join} from 'node:path'
import fs from 'node:fs'
import assert from 'node:assert/strict'
const pw=await import('playwright-core')
const {chromium}=pw
const test=process.argv.includes('--draft')
const root=process.env.MERIDIAN||'.'
const dest=resolve(process.env.MERIDIAN_INSPECT||((test||process.argv.includes('--proof'))?root+'/app-test/check':'../qa/gallery'))
const source=pathToFileURL(resolve(process.env.MERIDIAN_VIEWS||(test?root+'/app-test/Survey.html':'../delivery/Overlook-Views.html'))).href
fs.mkdirSync(dest,{recursive:true})
const b=await chromium.launch({channel:'chrome',headless:true,args:['--disable-background-timer-throttling','--disable-renderer-backgrounding','--no-first-run','--autoplay-policy=no-user-gesture-required']})
const warnings=[]
let rec={}
try{
 for(let mobile of (process.argv.includes('--wide')?[false]:[false,true])){
  const page=await b.newPage({viewport:mobile?{width:390,height:844}:{width:1680,height:945},deviceScaleFactor:1,isMobile:mobile,hasTouch:mobile,reducedMotion:'reduce',locale:'zh-CN'})
  page.setDefaultTimeout(16000)
  page.on('pageerror',e=>{console.error(e);warnings.push(String(e))})
  page.on('request',r=>{if(/https?:/.test(r.url().slice(0,10)))warnings.push(r.url())})
  page.on('console',e=>{if(e.type()==='error'){warnings.push(e.text().slice(0,200));console.log('ERR',e.text().slice(0,200))}})
  let key=mobile?'phone':'wide'
  rec[key]={stations:[]}
  const snap=async k=>{await page.waitForTimeout(140);await page.screenshot({path:join(dest,key+'-'+k+'.jpg'),type:'jpeg',quality:93})}
  const ready=async k=>{await page.waitForFunction(i=>Number(document.getElementById('scene').dataset.index)===i && document.getElementById('fail').hidden,k)}
  await page.goto(source,{waitUntil:'domcontentloaded',timeout:60000})
  await ready(0)
  for(let i=0;i<6;i++){
    if(i){if(mobile)await page.locator('nav button').nth(i).tap()
    else await page.keyboard.press(String(i+1))}
    await ready(i)
    if(i===0&&!mobile)await snap('intro')
    await page.evaluate(()=>$('hint').style.opacity=0)
    await snap(i+'-0')
    const info=await page.evaluate(()=>{
      let b=q=>document.querySelector(q).getBoundingClientRect()
      let t=b('.titles'),r=b('.sight'),a=b('.art'),g=b('.toolbar'),n=b('nav')
      let overlap=(p,q)=>Math.max(0,Math.min(p.right,q.right)-Math.max(p.left,q.left))*Math.max(0,Math.min(p.bottom,q.bottom)-Math.max(p.top,q.top))
      return {id:canvas.dataset.index,name:$('title').textContent,texture:canvas.dataset.size,errors:gl.getError(),nodes:document.querySelectorAll('nav [aria-current=true]').length,overlap:overlap(t,r)+overlap(t,n)+overlap(n,r)+overlap(a,g),fov:fov()}
    })
    console.log(key,info.name,info.texture,info.errors,info.overlap)
    rec[key].stations.push(info)
    assert.equal(info.errors,0);assert.equal(info.nodes,1);assert.equal(info.overlap,0)
    if(!mobile||!test)for(let j=1;j<4;j++){
      if(mobile)await page.locator('#focus').tap()
      else await page.keyboard.press('Space')
      await snap(i+'-'+j)
      const actual=await page.evaluate(()=>[sub,ang,tilt,gate,$('cue').textContent])
      assert.equal(actual[0],j)
    }
  }
  await page.locator('#reset').click()
  const state=async()=>await page.evaluate(()=>[ang,tilt,gate,idx,spin])
  let base=await state()
  if(mobile){
    const cdp=await page.context().newCDPSession(page)
    const touch=(type,points)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints:points.map(([x,y],id)=>({x,y,id}))})
    await touch('touchStart',[[131,401]])
    await touch('touchMove',[[263,552]])
    await touch('touchEnd',[])
    await touch('touchStart',[[53,451],[152,451]])
    await touch('touchMove',[[45,452],[286,452]])
    await touch('touchEnd',[])
  }else{
    await page.mouse.move(440,421);await page.mouse.down();await page.mouse.move(870,589,{steps:14});await page.mouse.up()
    await page.mouse.wheel(0,-382)
  }
  await page.waitForTimeout(240)
  let moved=await state()
  rec[key].move=[base,moved]
  assert.ok(Math.abs(base[0]-moved[0])>5&&Math.abs(base[1]-moved[1])>2&&moved[2]<base[2])
  await page.locator('#clear').click();await snap('clean')
  assert.equal(await page.locator('#ui').getAttribute('class'),'clean')
  await page.locator('#reveal').click()
  await page.locator('#sound').click()
  await page.waitForFunction(()=>track.currentTime>.25)
  rec[key].music=await page.evaluate(()=>track.currentTime)
  await page.locator('#sound').click()
  await page.locator('#sweep').click()
  await page.waitForTimeout(1213)
  let spun=await state()
  rec[key].sweep=spun
  assert.ok(spun[4]&&Math.abs(spun[0]-moved[0])>.4)
  await page.locator('#sweep').click()
  if(!mobile){
   await page.locator('#screen').click()
   await page.waitForFunction(()=>!!document.fullscreenElement)
   rec[key].fullscreen=true
   await page.locator('#screen').click()
   await page.waitForFunction(()=>!document.fullscreenElement)
   await page.keyboard.press('v')
   await page.keyboard.press(']')
   await ready(0)
   await page.keyboard.press('[')
   await ready(5)
   rec[key].wrap=true
  }else{
    await page.setViewportSize({width:844,height:390})
    await page.locator('#reset').click()
    await snap('rotated')
    rec[key].rotated=true
  }
  await page.close()
 }
 assert.deepEqual(warnings,[])
}finally{
 rec.warnings=warnings
 fs.writeFileSync(join(dest,'checks.json'),JSON.stringify(rec,null,2))
 await b.close()
}
