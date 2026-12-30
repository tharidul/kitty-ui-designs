// Run with Node and playwright-core. No web server or account is needed.
const {chromium} = require('playwright-core');
const fs = require('node:fs');
const assert = require('node:assert/strict');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const root = path.resolve(__dirname, '..');
const output = process.argv[2];
const prompts = new Map();
for (const guide of ['components','prompts']) {
  const md = fs.readFileSync(path.join(root,'skills/kitty/references',guide+'.md'),'utf8');
  for (const part of md.split(/^### /m).slice(1)) {
    const [heading,...body] = part.split('\n');
    const id = heading.match(/\x60([a-z]\d+)\x60/)?.[1] || heading;
    if (!/^[a-z]\d+$/.test(id)) continue;
    prompts.set(id,body.slice(guide==='components'?2:0).join('\n').split(/^## /m)[0].trim());
  }
}
assert.equal(prompts.size,208);

async function checkComponents(browser) {
  const page=await browser.newPage({offline:true,hasTouch:true});
  const errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto(pathToFileURL(path.join(root,'index.html')).href+'#library/components/buttons-actions');
  await page.evaluate(()=>document.fonts.ready);
  for(const width of [320,360,390,660,661,768,981,1024,1440]){
    await page.setViewportSize({width,height:800});
    const issues=await page.evaluate(()=>{
      const failures=[];
      function measure(stage){
        const key=stage.dataset.key;
        const rect=stage.getBoundingClientRect();
        if(stage.scrollWidth>stage.clientWidth+1)failures.push(key+' overflow');
        for(const el of stage.querySelectorAll('button,a,summary')){
          if(el.closest('details:not([open])') && !el.matches('summary')) continue;
          const b=el.getBoundingClientRect();
          if(!b.width || !b.height)continue;
          if(b.width<43.9 || b.height<43.9) failures.push(key+' small target '+el.textContent.trim());
          if(b.left<rect.left-1 || b.right>rect.right+1 || b.top<rect.top-1 || b.bottom>rect.bottom+1)
            failures.push(key+' clipped '+el.textContent.trim());
        }
        // Measure the visible label itself, since the outer target can fit even
        // when a baseline-aligned SVG touches the text. Skip stacked navigation.
        for(const icon of stage.querySelectorAll(':is(button,a,summary) > svg.ico')){
          const control=icon.parentElement;
          if(control.closest('.nav-phone'))continue;
          const label=[...control.childNodes].find(n=>n.nodeType===Node.TEXT_NODE && n.textContent.trim());
          if(!label)continue;
          const range=document.createRange();
          range.selectNodeContents(label);
          const text=range.getBoundingClientRect(), svg=icon.getBoundingClientRect();
          if(!text.width || !svg.width)continue;
          const gap=Math.max(text.left-svg.right,svg.left-text.right);
          const offset=Math.abs(text.top+text.bottom-svg.top-svg.bottom)/2;
          const minGap=control.matches('.component-only > .solid')?buttonStyle.gap:4;
          if(gap<minGap-.5 || offset>2)
            failures.push(key+' '+label.textContent.trim()+' icon gap '+gap+' offset '+offset);
        }
        const tabs=stage.querySelectorAll('.nav-phone nav button');
        if(tabs.length && tabs[0].offsetTop!==tabs[tabs.length-1].offsetTop)
          failures.push(key+' wrapped bottom navigation');
        if(stage.classList.contains('button-stage') && stage.classList.contains('isolated')){
          const b=stage.querySelector('button').getBoundingClientRect();
          if(b.height!==buttonStyle.height) failures.push(key+' button height '+b.height);
        }
      }
      const components=catalogOrder.filter(d=>d.family.category==='components');
      grid.replaceChildren(...components.map(d=>{
        const article=document.createElement('article');
        showCard(article,d);
        return article;
      }));
      if(document.documentElement.scrollWidth>innerWidth) failures.push('page overflow');
      for(const stage of grid.querySelectorAll('.scene'))measure(stage);
      const first=grid.firstElementChild;
      const dimensions=()=>[...grid.children].map(card=>[card.offsetWidth,card.offsetHeight,card.offsetTop,card.offsetLeft].join(',')).join('|');
      const initial=dimensions();
      const extra=document.createElement('div');
      extra.style.height='600px';
      first.querySelector('.scene').append(extra);
      if(dimensions()!==initial)failures.push('expanded preview changed gallery geometry');
      extra.remove();
      if(innerWidth===981 && grid.firstChild.offsetWidth<304)failures.push('cramped cards at 981px');
      if(innerWidth<=390){
        for(const d of components){
          detail(d);
          if(d.example){
            dialog.querySelector('.usage').open=true;
            mount(dialog.querySelector('.usage .sandbox'),d,{},true);
          }
          if(dialog.scrollWidth>dialog.clientWidth+1)failures.push(d.key+' dialog overflow');
          for(const stage of dialog.querySelectorAll('.sandbox'))measure(stage);
        }
        dialog.close();
      }
      return failures;
    });
    assert.deepEqual(issues,[],width+'px '+issues.join(', '));
  }
  assert.deepEqual(errors,[]);
  await page.close();
  console.log('80 component layouts at nine widths and mobile dialogs passed');
}

async function test(browser,width) {
  const page = await browser.newPage({offline:true,hasTouch:width===390,viewport:{width,height:900}});
  page.setDefaultTimeout(3500);
  const errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  await page.route('**/*',r=>r.request().url().startsWith('file:')?r.continue():r.abort());
  await page.addInitScript(()=>{
    Object.defineProperty(navigator,'clipboard',{value:{writeText:async text=>{window.copied=text}}});
  });
  const url=pathToFileURL(path.join(root,'index.html')).href;
  await page.goto(url+'#library/components/buttons-actions');
  await page.evaluate(()=>document.fonts.ready);
  const keys = await page.evaluate(()=>catalogOrder.map(d=>d.key));
  assert.deepEqual(keys.slice().sort(),[...prompts.keys()].sort());
  const filtered=page.locator('#grid .scene');
  assert.deepEqual(await filtered.evaluateAll(nodes=>nodes.map(n=>n.dataset.key)),['c32','c33','c34','c35','c36','c37','c38']);
  if(output)await page.locator('#grid').screenshot({path:path.join(output,width+'-filter.png')});
  const primary=page.locator('#grid [data-key=c32] button');
  if(width===390)await primary.tap();else await primary.click();
  assert.equal(await page.locator('#grid [data-key=c32] output').innerText(),'Published');
  const results=[];
  for (let start=0;start<keys.length;start+=12) {
    const batch=keys.slice(start,start+12);
    const rows=await page.evaluate(ids=>{
      grid.replaceChildren();
      return ids.map(id=>{
        const card=document.createElement('article');
        grid.append(card);
        showCard(card,byKey.get(id),{});
        const scene=card.querySelector('.scene');
        const size=()=>[card.offsetWidth,card.offsetHeight,scene.offsetHeight].join(',');
        const initial=size();
        if(initial!==[grid.firstChild.offsetWidth,grid.firstChild.offsetHeight,grid.firstChild.querySelector('.scene').offsetHeight].join(','))
          throw Error('Unequal card size '+id);
        if (!scene.firstElementChild) throw Error('Empty preview '+id);
        if(id==='u8') {
          const trigger=scene.querySelector('.disclose');
          trigger.click();
          if (scene.querySelector('.options').hidden) throw Error('Disclosure did not open');
          trigger.click();
        }
        const controls=scene.querySelectorAll('.comparison > .choices button');
        if (id!=='u8' && ['ux','polish'].includes(byKey.get(id).family.category)) {
          if (controls.length!==2) throw Error('Missing comparison '+id);
          for (const control of controls) {
            control.click();
            if(size()!==initial)throw Error("Comparison resized card "+id);
            if (control.getAttribute('aria-pressed')!=='true') throw Error('Comparison state '+id);
          }
        }
        const task=scene.querySelectorAll('[data-task]')[1];
        if (byKey.get(id).family.category==='themes') {
          task.click();
          if(scene.querySelector('[role=status]').textContent!=='2 of 3') throw Error('Theme progress '+id);
          task.click();
        }
        window.copied=null;
        card.querySelector('.copy-icon').click();
        return {id,text:window.copied,overflow:scene.scrollWidth>scene.clientWidth+2};
      });
    },batch);
    for (const {id,text,overflow} of rows) {
      assert.ok(text===prompts.get(id),'Copy mismatch '+id);
      results.push({id,overflow});
    }
    if (output) {
      await page.evaluate(()=>document.querySelectorAll('#grid .copy-icon').forEach(b=>copyFeedback(b,false)));
      await page.waitForTimeout(240);
      await page.locator('#grid').screenshot({path:path.join(output,width+'-'+start+'.png'),animations:'disabled'});
    }
  }
  assert.deepEqual(results.filter(item=>item.overflow),[]);
  console.log(width,results.length,'matched. Inspect overflow:',results.filter(x=>x.overflow).map(x=>x.id));
  if(output) fs.writeFileSync(path.join(output,width+'.json'),JSON.stringify(results,null,2));
  await page.evaluate(()=>{
    for(const d of data.filter(d=>d.example)){
      const target=document.createElement('div');
      target.className='sandbox';
      grid.append(target);
      mount(target,d,{},true);
      if(!target.childElementCount)throw Error('Missing example '+d.key);
      target.remove();
    }
  });
  const pilot=['c32','c33','c34','c35','c36','c37','c38','c11','c15'];
  await page.evaluate(ids=>{
    grid.replaceChildren();
    for(const id of ids){
      const card=document.createElement('article');
      grid.append(card);
      showCard(card,byKey.get(id));
    }
  },pilot);
  if(output)await page.locator('#grid').screenshot({path:path.join(output,width+'-buttons.png')});
  const scene=id=>page.locator('#grid .scene[data-key='+id+']');
  const button=id=>scene(id).locator('button').first();
  for(const id of pilot) {
    assert.equal(await scene(id).locator('.kthumb,.kphoto,.sparkbars,.guideList').count(),0);
    await scene(id).locator('..').locator('.about').click();
    await page.locator('.usage summary').click();
    await page.locator('.usage .sandbox > *').first().waitFor();
    if(id==="c34"){
      const usage=page.locator(".usage .sandbox");
      await usage.locator(".klink").click();
      const sameRow=await usage.evaluate(el=>{
        const total=el.querySelector("b").getBoundingClientRect();
        const button=el.querySelector(".klink").getBoundingClientRect();
        return total.top<button.bottom && total.bottom>button.top &&
          el.querySelector(".kpanel").getBoundingClientRect().top>=button.bottom;
      });
      assert.ok(sameRow,"Ghost disclosure must stay beside total and above breakdown");
    }
    await page.keyboard.press('Escape');
  }
  for(const id of ['c32','c33','c34','c36','c37']){
    assert.equal(await scene(id).locator('button').count(),1);
    await button(id).press('Enter');
    if(id==='c33'){
      await page.locator('dialog.buttonPreview[open]').waitFor();
      await page.keyboard.press('Escape');
      await page.locator('dialog.buttonPreview').waitFor({state:'detached'});
    }
    if(id==='c34')assert.equal(await button(id).getAttribute('aria-expanded'),'true');
    if(id==='c36')assert.equal(await button(id).getAttribute('aria-pressed'),'true');
  }
  const loading=button('c37');
  const size=await loading.boundingBox();
  await loading.press('Space');
  assert.match(await loading.innerText(),/Saving/);
  await page.waitForFunction(()=>document.querySelector('#grid [data-key=c37] button').textContent.includes('Saved'));
  assert.equal((await loading.boundingBox()).width,size.width);
  await button('c35').click();
  await page.locator('dialog[open] .light').click();
  await button('c35').click();
  await page.locator('dialog[open] .solid').click();
  await scene('c35').getByText('Undo').click();
  const more=scene('c38').getByLabel('Export format',{exact:true}).first();
  await more.scrollIntoViewIfNeeded();
  await more.focus();
  await more.press('ArrowDown');
  await scene('c38').locator('[role=menuitemradio]').first().waitFor();
  await page.keyboard.press('Escape');
  await page.waitForFunction(()=>document.activeElement.getAttribute('aria-label')==='Export format');
  await button('c11').press('ArrowRight');
  assert.equal(await scene('c11').locator('[aria-pressed=true]').innerText(),'Week');
  await scene('c15').getByText('Travel').click();
  assert.equal(await scene('c15').locator('[aria-pressed=true]').count(),2);
  await page.evaluate(()=>{
    grid.replaceChildren();
    for(const id of ["u3","m18","c1","c2","c3","c4","c10","c17","c18","c19","c39","c41","c45","c51","c53","c57","c73"]){
      const card=document.createElement("article");
      grid.append(card);
      showCard(card,byKey.get(id));
    }
  });
  await button("m18").press("Space");
  assert.equal(await button("m18").getAttribute("aria-checked"),"true");
  const plans=scene("u3").locator(".after .law-buttons");
  await plans.getByText("Free").click();
  await plans.getByText("Team").click();
  assert.equal(await plans.evaluate(el=>getComputedStyle(el,"::after").transitionDuration),"0.22s");
  await page.emulateMedia({reducedMotion:"reduce"});
  await plans.getByText("Pro").press("Space");
  assert.equal(await plans.locator("[aria-pressed=true]").innerText(),"Pro");
  assert.deepEqual(await plans.evaluate(el=>{
    const indicator=getComputedStyle(el,"::after");
    const selected=getComputedStyle(el.querySelector('[aria-pressed=true]'));
    return [indicator.height,indicator.boxShadow,selected.outlineStyle];
  }),["3px","none","solid"]);
  assert.equal(await plans.evaluate(el=>getComputedStyle(el,"::after").transitionDuration),"0s");
  assert.ok(await plans.evaluate(el=>Math.abs(new DOMMatrix(getComputedStyle(el,"::after").transform).m41-el.children[1].offsetLeft)<1));
  await button("m18").press("Space");
  assert.equal(await button("m18").getAttribute("aria-checked"),"false");
  for(const id of ["c1","c2","c3"]){
    await button(id).click();
    await page.locator("dialog.sampleDialog[open]").waitFor();
    await page.keyboard.press("Escape");
    await page.locator("dialog.sampleDialog").waitFor({state:"detached"});
    assert.ok(await button(id).evaluate(b=>document.activeElement===b),id);
  }
  await scene("c4").getByText("Show toast").click();
  await scene("c4").locator(".snack:popover-open").getByLabel("Dismiss").click();
  await button("c10").click();
  assert.ok(await button("c10").isDisabled());
  await button("c17").click();
  assert.equal(await scene("c17").locator(".profile").getAttribute("aria-busy"),"false");
  await scene("c18").getByText("2",{exact:true}).click();
  assert.match(await scene("c18").innerText(),/11–20/);
  await button("c19").click();
  assert.match(await button("c19").getAttribute("aria-label"),/^2/);
  await scene("c39").locator("input").fill("");
  await page.keyboard.press("Tab");
  assert.equal(await scene("c39").locator("input").getAttribute("aria-invalid"),"true");
  await scene("c41").locator("input").fill("art");
  await button("c41").click();
  assert.equal(await scene("c41").locator("input").inputValue(),"");
  await scene("c45").locator("input").fill("1");
  assert.ok(await button("c45").isDisabled());
  await scene("c51").locator("input").press("ArrowRight");
  assert.match(await scene("c51").innerText(),/120%/);
  await scene("c53").getByText("Studio",{exact:true}).click();
  assert.equal(await scene("c53").locator("[aria-current]").innerText(),"Studio");
  assert.equal(await scene("c57").locator(".kspin").evaluate(el=>getComputedStyle(el).animationName),"none");
  await button("c73").click();
  assert.ok(await button("c73").isDisabled());
  assert.deepEqual(errors,[]);
  await page.close();
}
(async()=>{
  if(output)fs.mkdirSync(output,{recursive:true});
  const browser=await chromium.launch({executablePath:process.env.CHROME_PATH || '/opt/google/chrome/chrome'});
  try {await checkComponents(browser);for(const width of [1440,390]) await test(browser,width)}
  finally {await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
