/* SPOILERS. The right answer to everything, step by step. */
module.exports=async({N,X,fouille,enigme,dit,suite,ouvre,clic,shot,p,w})=>{
await fouille('c67',['carte','plan']);await suite('c67','armoire');await fouille('armoire',['blouse','gilet','veste','demandes','consignes','service']);await suite('c67','couloir');
await enigme('couloir',async()=>{await dit('t|blouse');await dit('m|rien');await dit('d|0')});/* a wrong answer first: a red card, then back to the same screen */
await clic('.view .main-');await shot('back');await dit('d|1');await clic('.tr [data-x=tok]',900);
await enigme('quai',()=>dit('f|3'));await suite('valise','porte66');
await enigme('porte66',async()=>{await dit('t|gilet');await dit('m|draps');await dit('d|1')});
await fouille('c66',['caisse','deposition','journal','recu']);await suite('c66','resto');
await enigme('resto',async()=>{await dit('5');await dit('5');await dit('t|veste');await dit('m|2')});
await fouille('cuisine',['manteau','poincon']);await suite('cuisine','fourgon');
await enigme('fourgon',async()=>{await dit('t|manteau');await dit('m|poincon')});
await enigme('six',async()=>{await dit('k|4');await dit('0');await dit('1')});
await fouille('dedans',['page','mot']);await suite('dedans','aiguilleur');
await enigme('aiguilleur',async()=>{for(let i=0;i<7;i++)await dit('1');await dit('a|1')});await clic('.main-',900);await shot('card-retour');
await enigme('retour',()=>dit('p|67'));await enigme('chambre',()=>dit('g|0'));await suite('boite','cacher');
await enigme('cacher',async()=>{for(const k of[0,1,2,3,4,5])await dit(k)});
await enigme('delmas',async()=>{await dit('q0|1');await dit('q1|3');await dit('q2|0')});await suite('montre','salon');
await ouvre('salon');await clic('.view [data-x=tmot]',600);await shot('tmot');
await enigme('mot',async()=>{await dit('a|2');await dit('b|3')});await clic('.main-',700);
await enigme('salon',async()=>{await dit('t|veste');await dit('m|compote de pommes froide, sans sucre')});await suite('basile','neuf');
await enigme('neuf',async()=>{for(const k of[4,8,2,6,1,9,3,7,0])await clic(`.tr [data-x=tg][data-a="${k}"]`,300)});
await enigme('lettre',async()=>{for(const[j,k]of[1,2,0,1,1,1].entries()){await clic(`.tr [data-x=to][data-a="${j}"]`,300);await dit(`l${j}|${k}`)}});await shot('end');
if(!await p.locator('.tale').count())throw Error('no ending')};
