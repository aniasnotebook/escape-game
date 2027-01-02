"""The first pages of the board: how to read it, the mission, the back and the bench, the puzzles, the buttons."""
import texts as T
N={s['id']:s['name'] for s in T.S}
def start(b):
    def chips(L):return ''.join(f'<div style="display:flex;gap:12px;align-items:baseline;padding:7px 0;border-top:1px solid #DCDCE4"><b style="width:56px;flex:none">{i}</b><span>{b.amp(N[i])}</span></div>' for i in N if i[0]==L)
    def box(c):return f'<div style="background:#fff;border-radius:12px;padding:20px 24px;width:330px;box-sizing:border-box"><h2 style="margin:0;font-size:30px;line-height:38px">{c[0]}. {b.amp(c[1])}</h2><p style="color:#55555F;margin:4px 0 12px">{b.amp(c[2])}</p>{chips(c[0])}</div>'
    C={c[0]:c for c in T.CH};ar='<div style="margin-top:60px;font-size:44px" aria-hidden="true">→</div>'
    h='<div class="hd"><h1>Les lampes '+T.NOM+', carte par carte</h1></div><div style="width:1500px;margin:0 0 36px"><p>Tous les textes du jeu, dans l’ordre où on les lit. Pour chaque carte : la carte elle-même, l’énigme s’il y en a une, toutes les phrases qui s’affichent, puis les indices.</p><p style="margin-top:12px">Chaque carte a un nom court, comme <b>B5</b>. Il suffit de le citer pour me faire une remarque. Attention, toutes les réponses sont écrites.</p></div>'
    h+=f'<div style="display:flex;gap:22px;align-items:flex-start">{box(C["A"])}{ar}<div style="display:flex;flex-direction:column;gap:20px">{box(C["B"])}<p style="text-align:center;font-weight:600;background:#FFE2B0;color:#5C3A00;border-radius:18px;padding:4px 0">en même temps</p>{box(C["C"])}</div>{ar}{box(C["D"])}{ar}{box(C["E"])}{ar}{box(C["F"])}</div>'
    return h,2080
im=lambda n,w,h,r=12:f'<img src="@{n}.jpg@" alt="" style="width:{w}px;height:{h}px;display:block;border-radius:{r}px">'
def choices(b):
    return [('K3','ch','K3 · Le dos des cartes',f'<div class="hd"><span class="id">K3</span><h1>Le dos</h1></div>{b.card("c2_K3","")}',520),
    ('T3','ch','T3 · Le tableau et l’établi',f'<div class="hd"><span class="id">T3</span><h1>Le tableau et l’établi</h1></div><div style="display:flex;gap:28px"><div><p class="cap n">La pièce, sur ordinateur</p>{im("t_large",1400,788)}</div><div><p class="cap n">Sur téléphone</p>{im("t_haut",525,788)}</div></div><div style="display:flex;gap:28px;margin-top:28px"><div><p class="cap n">Pendant le jeu</p>{im("j_pc",1400,875)}</div><div><p class="cap n">Sur téléphone</p>{im("j_tel",404,875,24)}</div></div>',2034)]
def order(b):
    A=T.AFF
    return f'<div class="hd"><span class="id">A0</span><h1>L’ordre de mission</h1><span class="tg">avant la première carte</span></div><div style="display:flex;gap:28px"><div><p class="cap n">Sur ordinateur</p>{im("mi_pc",1180,738)}</div><div><p class="cap n">Sur téléphone</p>{im("mi_tel",341,738,22)}</div></div><div class="sec">Les textes</div>'+b.table(['Où','Texte'],[('Titre',T.nom(A['n'])),('Sur la page d’accueil',T.nom(A['but'])),('L’affaire',T.nom(A['x'])),('Mission',T.nom(A['m'])),('Délai',T.nom(A['d'])),('Boutons','Accepter la mission. Sans chrono.')],[26,74]),1630
def words(b):
    g=[('Fouiller une pièce','Fouiller. Regarder encore, quand il reste un détail sans importance. « Touchez ce qui vous intrigue. »'),('Essayer un objet','Essayer un objet. « Quel objet essayez-vous ? » L’essayer sur… Mettre dans le sac. Revoir la carte. A servi.'),
    ('Chaque objet du sac','Sur quoi essayer le tournevis ? … la vitre rouge ? … la vitre bleue ? … la manivelle ? … la première valve ? … la dernière valve ?'),('Le cocher','Au cocher. « Et à quel numéro ? » demande le cocher.'),('Sous la carte','Défausser. Indice. Sac. Carnet. Retourner. Comparer.'),('Sous le tableau','Défausse. Indice. Sac. Carnet. Pause. Ranger. Tout voir. Grouper.'),('Carte rouge','D’accord')]
    return '<div class="hd"><span class="id">M1</span><h1>Les boutons et les petits mots</h1></div><p style="margin-bottom:20px">Ceux qui reviennent dans tout le jeu. Les autres sont sur la page de leur carte.</p>'+b.table(['Où','Texte'],g,[26,74]),1480
def puzzles(b):
    """every puzzle, in the order of play"""
    Q=[('A4','Ranger huit témoignages sur sept nuits. Deux vols à la même heure, une main gauche et une main droite : ils sont deux.','Déduire'),
('A10','Retrouver l’ordre des gestes du voleur grâce à la suie, à la cire et au tournevis ébréché. Cet ordre sert encore en E1, puis en E3.','Observer'),
('B1','Un message chiffré. On part du prénom Ada, puis d’un nom de rue du plan.','Déchiffrer'),
('B5','Tourner assez vite pour voir l’image, puis remettre quatre moments d’une nuit dans l’ordre.','Lumière et mécanique'),
('B7','Plier la lettre pour en faire apparaître une autre.','Lire autrement'),
('B8','Fouiller une pièce vide, et faire le portrait de celui qui l’habite.','Enquêter'),
('C2','Deux textes l’un sur l’autre, et une vitre de couleur pour chacun.','Lumière'),('C3','Trouver la seule maison qui convient aux quatre renseignements.','Logique'),
('C5','Chaque fenêtre se répète un moment, puis change. Une seule ne change jamais. Il faut lui répondre.','Signal'),
('D3','À l’œil, trois valves sont parfaites. Il faut penser à les peser.','Science'),
('D4','Tendre un fil sur le plan pour trouver une maison.','Géométrie'),
('E3','L’ordre des vis, vu de l’autre côté de la porte.','Espace'),
('F3','Démonter un faux, ligne par ligne, avec les cartes trouvées, puis dire qui écoute derrière la porte.','Prouver')]
    return '<div class="hd"><span class="id">P1</span><h1>Les énigmes, une par une</h1></div>'+b.table(['Carte','Nom','Ce qu’on fait','Genre'],[(a,N[a],e,f) for a,e,f in Q],[9,26,47,18]).replace('class="a"',''),1480
