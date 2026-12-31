// The house rules, in words: looks for anything the family does not want, in both languages, in every story and in the app: node tests/words.js [p|m|t|l]
const fs=require('fs'),L=require('./lib');
const BAN={
 magic:/\b(magi\w*|sorc\w+|occult\w*|witch\w*|wizard\w*|spells?|curse[ds]?|enchant\w*|ghosts?|spirits?|demon\w*|devil\w*|lucifer\w*|satan\w*|hell|crystal ball|tarot\w*|fortune.?tell\w*|horoscope\w*|zodiac\w*|amulet\w*|talisman\w*|potions?|cauldron\w*|rituals?|séances?|haunt\w*|vampir\w*|supernatural|omens?|jinx|sortil\w+|sorci\w+|envoût\w+|fant[ôo]mes?|esprits? frappeurs?|démons?|diables?|diabl\w+|enfer|maléf\w+|mal[ée]dic\w+|voyante?s?|grimoire\w*|chaudrons?|ensorcel\w*|féeri\w*|hant[ée]\w*|surnaturel\w*|pentac\w*)\b/gi,
 music:/\b(music\w*|musi[cq]\w*|songs?|sing(s|ing|er|ers)?|sang|melod\w*|mélod\w*|tunes?|orchestr\w*|concerts?|opera|opéra|pianos?|violin\w*|violons?|flutes?|flûtes?|trumpet\w*|trompettes?|drums?|tambours?|guitar\w*|harps?|harpes?|cello|violoncelle|waltz\w*|valses?|danc\w+|dans(e|er|es|eur|euse)|chants?|chanson\w*|chant(er|e|ait|eur|euse)|gramophone\w*|phonograph\w*|whistl\w+|siffl\w+|humm\w+|fredonn\w+|jazz|choir|chorale|bells?|cloches?|chimes?|carillon\w*|sonat\w*)\b/gi,
 drink:/\b(wines?|vins?|beers?|bières?|whisk\w+|brandy|cognac|champagne|port wine|sherry|gin|rum|rhum|vodka|liqueurs?|liquor|alcohol\w*|alcool\w*|drunk\w*|ivre\w*|ivrogne\w*|toast(ed)? to|tavern\w*|pubs?|bars? counter|cellar of wine|cocktail\w*|apéritif|bouteilles? de|corkscrew\w*|tire-bouchon|goblets?|carafe\w*|decanter\w*)\b/gi,
 smoke:/\b(cigar\w*|tobacco|tabac|smok(e|es|ed|ing) (a|his|her|room)|fumoir|pipe tobacco|snuff\w*|ashtray\w*|cendrier\w*|matchbox\w*|briquet)\b/gi,
 gambling:/\b(gambl\w+|casinos?|bets?|betting|wager\w*|poker|roulette|lotter\w+|loterie|paris? sur|parie\w*|parier|dice|dés à jouer|card game|croupier\w*|jeux? d.argent|baccara\w*)\b/gi,
 pork:/\b(pork|bacon|ham|sausages?|lard|porc|jambon|saucisse\w*|lardons?|cochon\w*)\b/gi,
 romance:/\b(lovers?|in love|fall(s|en)? for|kiss\w*|fianc\w+|sweetheart\w*|romance|romantic\w*|affair with|mistress(es)?|jilted|amant\w*|amoureu\w+|bais(er|ers|a)|embrass\w+|séduc\w+|séduir\w*|maîtresse|love letters?|lettres? d.amour|mon amour|chérie?s?)\b/gi,
 death:/\b(murder\w*|kill(s|ed|er|ing)?|corpse\w*|blood\w*|meurtr\w*|assassin\w*|tu(é|ée|er|eur)\b|cadavre\w*|poison\w*|suicid\w*|pendu\w*|knife|dagger\w*|poignard\w*)\b/gi,
 faith:/\b(cross(es)?|croix|church\w*|église\w*|god|gods|dieux?|pray\w*|prièr\w*|priest\w*|prêtre\w*|angels?|anges?|saints?|idols?|idoles?|christmas|noël)\b/gi};
// said out loud and looked at by a person: words that are fine here, with the reason
const FINE=[['death',/kill time/i],['faith',/\bto cross\b|cross (under|the)|cross without/i],['romance',/schoolmistress|maîtresse d.école|maîtresse de maison/i]];
let bad=0;const flat=(o,w,out)=>{if(typeof o=='string')out.push([w,o]);else if(o&&typeof o=='object')for(const k in o)flat(o[k],w+'.'+k,out);return out};
const X=L.load(),src=fs.readFileSync(__dirname+'/../src/app.js','utf8'),a=src.indexOf('const TXT='),all=[];
for(const k in X)if(!process.argv[2]||process.argv[2]==k)flat(X[k],k,all);
all.push(...[...src.slice(a).matchAll(/'((?:[^'\\]|\\.){3,})'/g)].map(m=>['app',m[1]]).filter(x=>/ |^[A-ZÉÀ]/.test(x[1])&&!/[<{]/.test(x[1])));
for(const[w,t]of all){const s=t.replace(/<[^>]*>/g,' ');for(const k in BAN)for(const m of s.matchAll(BAN[k])){const near=s.slice(Math.max(0,m.index-30),m.index+m[0].length+30);if(FINE.some(([q,r])=>q==k&&r.test(near)))continue;bad++;console.log(k.padEnd(9),w.padEnd(20),'…'+near+'…')}}
console.log(`${all.length} texts read, ${bad?bad+' to look at':'nothing against the house rules'}`);process.exitCode=bad?1:0;
