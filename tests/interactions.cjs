// Offline interaction sweep. Use the real gallery routes, pagination and pointer events.
const {chromium}=require('playwright-core');
const path=require('node:path');
const fs=require('node:fs');
const {pathToFileURL}=require('node:url');
const root=path.resolve(__dirname,'..');
const out=process.argv[2];
const failures=[];
const url=pathToFileURL(path.join(root,'index.html')).href+'#library/components';
const targets={
  c4:1,c10:1,c11:1,c13:1,c15:1,c18:1,c24:1,c25:1,c26:1,c29:1,c38:1,
  c52:1,c53:1,c54:1,c59:1,c68:1,c70:1,c71:2,c72:1,c73:2,
  p11:1,p12:1,p13:1,p14:2,p15:1,p16:2,p17:1,p18:1
};
const overlayIDs='c1 c2 c3 c4 c5 c6 c8 c20 c28 c31 c33 c35 c38 c44 c48 c49 c50 c58'.split(' ');
async function sweep(browser,width,height,touch){
  const dir=out&&path.join(out,String(width));
  if(dir)fs.mkdirSync(path.join(dir,"rest"),{recursive:true});
  const page=await browser.newPage({viewport:{width,height},offline:true,isMobile:touch,hasTouch:touch});
  page.setDefaultTimeout(1800);
  let current='load';
  const report=[];
  function flag(message){failures.push([width,current,message]);console.error(width,current,message)}
  page.on('pageerror',e=>flag(e.message));
  const press=el=>touch?el.tap():el.click();
  await page.goto(url);
  await page.evaluate(()=>document.fonts.ready);
  if(touch){
    const select=page.locator('#section-picker');
    await select.selectOption('Buttons & Actions');
    if(await page.locator('#grid article').count()!==7)flag('button filter');
    await select.selectOption('');
  }
  for(let index=0;index<7;index++){
    const scenes=page.locator('#grid article .scene');
    for(const s of await scenes.all()){
      const key=current=await s.getAttribute('data-key');
      const controls=s.locator('button:visible, a:visible, summary:visible');
      const inputs=s.locator('input,textarea');
      try{
        await s.evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
        if(dir)await s.screenshot({path:path.join(dir,'rest',key+'.png')});
        switch(key){
          case 'c12':await press(s.locator('label'));break;
          case 'c14':case 'c51':await inputs.first().press('ArrowRight');break;
          case 'c39':await inputs.first().fill('');await inputs.first().press('Tab');break;
          case 'c40':await inputs.first().fill('synthetic');await press(controls.first());break;
          case 'c41':await inputs.first().fill('Coastal walks');break;
          case 'c42':await inputs.first().fill('Test '.repeat(16));break;
          case 'c45':await inputs.first().fill('12');break;
          case 'c46':case 'c47':case 'c61':await press(s.locator('label').last());break;
          case 'c50':await inputs.first().fill('L');break;
          case 'c64':await inputs.last().fill('#wrong');break;
          case 'c65':await inputs.last().fill('2020-01-01');break;
          case 'c66':await inputs.first().setInputFiles({name:'sample.txt',mimeType:'text/plain',buffer:Buffer.from('test')});break;
          default:await press(controls.nth(targets[key]||0));
        }
        const popup=page.locator('dialog[open],:popover-open').last();
        const overlay=overlayIDs.includes(key);
        if(overlay)await popup.waitFor();
        if(overlay||['c9','c74'].includes(key))await page.waitForTimeout(310);
        const bounds=await s.evaluate(el=>{
          const top=document.querySelector('dialog[open],:popover-open');
          const panel=top||el;
          const r=panel.getBoundingClientRect();
          const issues=[];
          if(r.left<-.5||r.right>innerWidth+.5||panel.scrollWidth>panel.clientWidth+1)issues.push('horizontal overflow');
          if(top&&(r.top<-.5||r.bottom>innerHeight+.5))issues.push('overlay offscreen');
          for(const node of panel.querySelectorAll('button,a,summary,label,[role=option],output,b,small')){
            if(!node.checkVisibility()||node.closest('[hidden]'))continue;
            const b=node.getBoundingClientRect();
            if(b.width<3||b.height<3)continue;
            if(b.left<r.left-1||b.right>r.right+1)issues.push('outside '+node.textContent.slice(0,24));
            if(top&&node.matches('button,[role=option]')&&(b.width<43.9||b.height<43.9))issues.push('small '+node.textContent.slice(0,15)+' '+Math.round(b.width)+'x'+Math.round(b.height));
            if(node.scrollWidth>node.clientWidth+2&&node.clientWidth&&getComputedStyle(node).overflowX==='hidden')issues.push('text clipped '+node.textContent.slice(0,20));
          }
          if(el.dataset.key==='c58' && top){
            const [first,second]=[...top.querySelectorAll('[role=menuitem]')].map(item=>item.getBoundingClientRect());
            if(second.top-first.bottom<4 || first.top-r.top<8 || r.bottom-second.bottom<8)
              issues.push('file menu row spacing');
            for(const item of top.querySelectorAll('[role=menuitem]')){
              const icon=item.querySelector('.ico').getBoundingClientRect();
              if(Math.abs(icon.left-item.getBoundingClientRect().left-12)>1)
                issues.push('file menu icon alignment');
            }
          }
          if(top && top.scrollHeight>top.clientHeight+2)issues.push('overlay unnecessarily scrolls');
          return {height:Math.round(r.height),issues};
        });
        if(bounds.issues.length)flag([...new Set(bounds.issues)].join(', '));
        report.push({key,...bounds});
        if(dir){
          if(!overlay)await page.waitForTimeout(160);
          const dest=path.join(dir,key+'.png');
          if(overlay)await page.screenshot({path:dest});
          else await s.screenshot({path:dest});
        }
        if(overlay){
          if(key==='c50'){
            await press(s.getByRole('option').first());
            if(!await inputs.first().inputValue().then(v=>v.length>1))flag('city selection lost');
          }else if(key==='c4')await press(popup.locator('button').first());
          else if(['c5','c6','c8','c28','c38','c44','c48'].includes(key)){
            await press(popup.locator('button').last());
            if(key==='c38' && !/SVG/.test(await controls.first().innerText()))flag('format not applied');
          }else if(key==='c49'){
            await press(popup.locator('label').last());
            await press(popup.getByText('Done'));
            if(!/Travel/.test(await controls.first().innerText()))flag('filter not applied');
          }else if(key==='c58'){
            await press(popup.getByText('Rename'));
            await s.locator('input').fill('LongSampleFileNameWithNoSpaces');
            await press(s.getByText('Save',{exact:true}));
            if(await s.evaluate(el=>el.scrollWidth>el.clientWidth))flag('rename overflow');
          }else if(key==='c20'){
            await popup.locator('input').fill('ProjectNameWithoutBreaks123456789');
            await press(popup.locator('form button'));
            if(await s.evaluate(el=>el.scrollWidth>el.clientWidth))flag('project name overflow');
          }else if(key==='c1'){
            await press(popup.locator('.sizes label').last());
            await press(popup.locator('.solid'));
          }
          else await page.keyboard.press('Escape');
          await popup.waitFor({state:'hidden'});
        }
      }catch(e){
        flag(e.message.split('\n').slice(0,3).join(' '));
        await page.keyboard.press('Escape');
      }
    }
    if(index<6)await press(page.locator('#pages button').last());
  }
  if(dir)fs.writeFileSync(path.join(dir,'results.json'),JSON.stringify(report,null,2));
  console.log(width,height,report.length,'interactions');
  if(new Set(report.map(row=>row.key)).size!==80)flag('incomplete component inventory');
  await page.close();
}
(async()=>{
  const browser=await chromium.launch({executablePath:process.env.CHROME_PATH||'/opt/google/chrome/chrome'});
  try{
    await Promise.all([[320,568,true],[667,320,true],[1280,800,false]].map(args=>sweep(browser,...args)));
  }finally{await browser.close()}
  if(failures.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exitCode=1});
