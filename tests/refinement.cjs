const fs=require('fs'),vm=require('vm'),assert=require('assert');
const html=fs.readFileSync(new URL('../Letterly.app/Contents/Resources/index.html',`file://${__filename}`),'utf8');
const nodes=[],ids={},messages=[];
function node(){return {dataset:{},style:{},value:'',textContent:'',children:[],classList:{add(){},remove(){},toggle(){}},setAttribute(){},append(...x){this.children.push(...x)},appendChild(n){this.children.push(n)},addEventListener(){},focus(){},click(){this.onclick?.()}}}
for(const m of html.split('<script>')[0].matchAll(/<([a-z]+)\b([^>]*)>/g)){const n=node();for(const a of m[2].matchAll(/([\w-]+)="([^"]*)"/g)){if(a[1]==='id')ids[a[2]]=n;if(a[1]==='class')n.className=a[2];if(a[1].startsWith('data-'))n.dataset[a[1].slice(5)]=a[2];}nodes.push(n)}
ids.language.value='English';ids.length.value='Balanced';ids.model.value='qwen2.5:7b';
const ctx=vm.createContext({document:{documentElement:{},body:node(),getElementById:id=>ids[id],querySelectorAll:q=>q==='[data-i18n]'?nodes.filter(n=>n.dataset.i18n):q==='.chip'?nodes.filter(n=>n.dataset.tone):[],querySelector:q=>nodes.find(n=>n.className===q.slice(1)),createElement:node,addEventListener(){}},navigator:{language:'en'},window:{webkit:{messageHandlers:{native:{postMessage:m=>messages.push(m)}}}},setTimeout,clearTimeout});
vm.runInContext(html.split('<script>')[1].split('</script>')[0],ctx);
ids.draft.value='Original rough email';ids.recipient.value='My manager';
ids.rewrite.click();ctx.window.receive({email:'First rewrite',subject:'Report',note:'Clearer.'});
ids.refinePanel.hidden=true;ids.refineToggle.click();assert.equal(ids.refinePanel.hidden,false);ids.refineClose.click();assert.equal(ids.refinePanel.hidden,true);ids.refineToggle.click();assert.equal(ids.refinePanel.hidden,false);
ids.email.value='First rewrite with my manual edit';ids.refineInput.value='Make it shorter';ids.refineApply.click();
assert.equal(messages.at(-1).action,'refine');assert.equal(messages.at(-1).email,'First rewrite with my manual edit');assert.equal(messages.at(-1).instruction,'Make it shorter');assert.equal(ids.email.readOnly,true);
ctx.window.receive({email:'Shorter email',subject:'Report',note:'Shortened.'});assert.equal(ids.email.value,'Shorter email');assert.equal(ids.refinePanel.hidden,true);assert.equal(ids.refineInput.value,'');assert.ok(!ids.conversation);assert.ok(!ids.note);
ids.refineInput.value='Warmer please';ids.refineApply.click();assert.equal(messages.at(-1).email,'Shorter email');ids.refineCancel.click();assert.equal(messages.at(-1).action,'cancel');ctx.window.receive({errorCode:'cancelled'});assert.equal(ids.email.value,'Shorter email');assert.equal(ids.refineInput.value,'Warmer please');assert.equal(ids.email.readOnly,false);
for(const lang of ['English','Spanish','French','German','Italian','Portuguese','Dutch','Irish']){ids.language.value=lang;ids.language.onchange();for(const n of nodes.filter(n=>n.dataset.i18n))assert.ok(n.textContent,lang+': '+n.dataset.i18n);assert.ok(ids.refineInput.placeholder)}
const before=messages.length;ids.refineInput.value=' ';ids.refineApply.click();assert.equal(messages.length,before);
for(const lang of ['English','Spanish','French','German','Italian','Portuguese','Dutch','Irish']){
 ids.language.value=lang;ids.language.onchange();const drafts=new Set();for(let i=0;i<8;i++){ids.example.click();drafts.add(ids.draft.value)}assert.equal(drafts.size,8);const first=Array.from(drafts)[0];ids.example.click();assert.equal(ids.draft.value,first);
}
console.log('PASS: refinements, cancellation, floating controls, eight languages, and eight cycling examples per language.');
