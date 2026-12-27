/* what each choice in the egg means later on */
'use strict';
const EMAP={ember:'fire',frost:'frost',storm:'storm',venom:'acid'};
const BT={
 saur:['Big lizard','Breath hits 20% harder.','Slow to turn around.',{br:.2}],
 brute:['Knuckle walker','Claws hit 25% harder.','Breath hits 20% softer.',{claw:.25,br:-.2}],
 serp:['Long neck','Reaches 25% further.','10% less health.',{reach:.25,hp:-.1}],
 bug:['Insect','Attacks 20% faster.','15% less health.',{fast:.2,hp:-.15}],
 wing:['Bird','Big jump comes back in half the time.','Claws hit 10% softer.',{jump:.5,claw:-.1}],
 moth:['Moth','Moves 20% faster and never leaves footprints.','20% less health.',{spd:.2,hp:-.2}],
 hydra:['Many necks','Every extra head breathes too.','Moves 12% slower.',{spd:-.12}],
 quad:['Four legs','20% more health and it runs things over.','Shorter reach.',{hp:.2,reach:-.12}],
 crab:['Crab','Takes 20% less damage.','Moves 12% slower.',{arm:.2,spd:-.12}]};
const PT={
 horns:[['None'],['Two horns','10% more double hits',{crit:.1}],['Nose horn','Claws hit 8% harder',{claw:.08}],['Crown','8% more health',{hp:.08}],['Side tusks','Whoever hits it gets hurt back',{thorn:.12}],['Feelers','Finds rare kaiju from further away',{nose:1}],['Blade crest','Claws hit 8% harder',{claw:.08}],['Feathers','Moves 6% faster',{spd:.06}],['Mushroom','Heals slowly',{mend:.006}],['Swept back','Breath hits 8% harder',{br:.08}]],
 back:[['None'],['Fins like blades','Breath hits 10% harder',{br:.1}],['Crystals','25% more heat from food',{heat:.25}],['Spikes','Whoever hits it gets hurt back',{thorn:.2}],['Shell','Takes 12% less damage',{arm:.12}],['Sail fins','Swims fast. 8% faster everywhere',{spd:.08}],0,['Fungus','Heals slowly',{mend:.01}]],
 hands:[['Claws','8% more double hits',{crit:.08}],['Fists','Knocks things flying',{kb:1}],['Scythes','Claws hit 12% harder',{claw:.12}],0,['Pincers','Stuns what it grabs',{stun:.5}]],
 tailT:[['Plain'],['Spiked club','Tail stuns',{tstun:1}],['Blade','Tail hits 40% harder',{tail:.4}],['Fan','Tail reaches 30% further',{treach:.3}]],
 wings:[['None'],['Leather','Big jump goes twice as far',{glide:1}],['Moth wings','Big jump leaves dust that slows things',{glide:.5,dust:1}]],
 heads:{1:['One'],3:['Three','Two more beams, 15% less health',{hp:-.15}],5:['Five','Four more beams, 28% less health',{hp:-.28}]},
 tails:{1:['One'],2:['Two','Tail hits 20% harder',{tail:.2}],3:['Three','Tail hits 35% harder, 5% slower',{tail:.35,spd:-.05}]},
 arms:{2:['Two'],0:['None','Bites 20% harder',{claw:.2}]},
 pat:[['Plain'],['Stripes'],['Spots'],['Cracked and glowing']]};
const TRK=['br','claw','reach','fast','jump','spd','hp','arm','crit','thorn','nose','mend','heat','kb','stun','tstun','tail','treach','glide','dust'];
const traits=(d,mut=[])=>{const o={};for(const k of TRK)o[k]=0;const add=q=>{if(q)for(const k in q)o[k]+=q[k]};add(BT[d.body]&&BT[d.body][3]);for(const k of['horns','back','hands','tailT','wings','heads','tails','arms']){if(k==='hands'&&d.arms===0)continue;const q=PT[k][d[k]];q&&add(q[2])}for(const m of mut)add(MU[m]&&MU[m][3]);/* fifteen points shared between three things */o.hp+=((d.def||5)-5)*.05;o.str=((d.pow||5)-5)*.05;o.spd+=((d.spd||5)-5)*.035;return o};
/* offered while it is growing: a change to the body that also does something */
const MU={
 heads:['Two more heads','They argue. Two more beams when it breathes.',d=>({...d,heads:d.heads===3?5:3,...(d.body==='saur'||d.body==='serp'||d.body==='hydra'?{}:{})}),{}],
 wings:['Wings','Big jump goes twice as far.',d=>({...d,wings:d.body==='moth'?2:1}),{}],
 shell:['A shell','Takes 12% less damage.',d=>({...d,back:4}),{}],
 crystal:['Crystals','25% more heat from food.',d=>({...d,back:2}),{}],
 spikes:['Spikes','Whoever hits it gets hurt back.',d=>({...d,back:3}),{}],
 club:['A club on its tail','Tail stuns whatever it hits.',d=>({...d,tailT:1}),{}],
 tails:['Another two tails','Tail hits 35% harder.',d=>({...d,tails:3}),{}],
 pincer:['Pincers','Stuns what it grabs.',d=>({...d,hands:4,arms:2}),{}],
 scythe:['Scythes','Claws hit 12% harder.',d=>({...d,hands:2,arms:2}),{}],
 crown:['A crown of horns','8% more health.',d=>({...d,horns:3}),{}],
 bigger:['Just bigger','15% more health and it looks it.',d=>({...d,bulk:Math.min(1.4,d.bulk+.14)}),{hp:.15}],
 burning:['Cracks all over','Glows in the dark. Breath hits 15% harder.',d=>({...d,pat:3}),{br:.15}]};
const mutFor=d=>{const ok=[];const has={heads:d.heads>3||d.body==='brute'||d.body==='crab'||d.body==='bug'||d.body==='moth',wings:d.wings>0||d.body==='crab',shell:d.back===4,crystal:d.back===2,spikes:d.back===3,club:d.tailT===1||d.body==='brute',tails:d.tails>1||d.body==='brute',pincer:d.hands===4||d.arms===0,scythe:d.hands===2||d.arms===0,crown:d.horns===3,bigger:d.bulk>1.3,burning:d.pat===3};for(const k in MU)if(!has[k])ok.push(k);const out=[];while(out.length<3&&ok.length)out.push(ok.splice(Math.random()*ok.length|0,1)[0]);return out};
const DPAL=['#3a3b35','#4c6b52','#2f4a5e','#35525a','#5b4537','#3d3a58','#5c1f26','#7f98a6','#56604f','#6a5a34','#1d1a24','#8a5a3a'],DPAL2=['#c9b88a','#a9a488','#8a7460','#c3cfd0','#ddd0bb','#5b4236','#74687a','#b9ac90','#9a7350','#e0c060'],DPAL3=['#e0682e','#8c3a1e','#c79a24','#1e9c8a','#4c8fc0','#6b1fa8','#8a3b4c','#1a3338','#e23d84','#f2ede0'];
const START={saur:{horns:9,back:1,tailT:0,bulk:1.12,head:1.12,snout:.5,tail:1.15,neck:.1},brute:{horns:1,back:0,hands:1,tail:.7,bulk:1.08,head:1.15,snout:.35},serp:{horns:3,back:5,neck:.3,head:1.2,snout:.6,bulk:1.05},bug:{horns:5,hands:2,back:0,tailT:2},wing:{horns:6,back:3,wings:1,neck:.25,head:1.2,snout:.75,armL:.9},moth:{horns:7,wings:2,back:0,head:1.15,snout:.3},hydra:{heads:3,arms:0,back:5,horns:4,tails:1,neck:.12,head:1.02,snout:.6},quad:{horns:2,back:4,tailT:1,bulk:1.15,head:1.2,snout:.6,neck:0},crab:{horns:5,hands:4,back:0,head:1.05,snout:.3,tailT:3}};
const BASE={body:'saur',bulk:1,neck:.2,armL:1,head:1.1,snout:.5,tail:1,horns:0,back:0,hands:0,tailT:0,pat:0,wings:0,heads:1,tails:1,arms:2,pow:5,def:5,spd:5,pitch:1};
const fresh=(b,o={})=>({...BASE,...START[b],body:b,...o}),any=a=>a[Math.random()*a.length|0];
/* a kaiju nobody has met before */
const wild=(r=Math.random)=>{const p=a=>a[r()*a.length|0],b=p(Object.keys(BT)),d=fresh(b,{c1:p(DPAL),c2:p(DPAL2),c3:p(DPAL3),pat:r()*4|0});const u=(a,c)=>+(a+(c-a)*r()).toFixed(2);d.bulk=u(.88,1.35);d.neck=u(-.1,.5);d.head=u(1,1.35);d.snout=u(.25,.95);d.tail=u(.7,1.4);d.armL=u(.8,1.3);if(r()<.6)d.horns=p([1,2,3,4,5,6,7,9]);if(r()<.6)d.back=p([1,2,3,4,5,7]);if(d.arms&&r()<.5)d.hands=p([0,1,2,4]);d.tailT=p([0,1,2,3]);if(r()<.2)d.wings=p([1,2]);if((b==='saur'||b==='serp'||b==='hydra')&&r()<.3)d.heads=p([3,5]);if(r()<.2&&b!=='brute')d.tails=p([2,3]);return d};
