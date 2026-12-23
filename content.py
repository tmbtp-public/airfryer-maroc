# -*- coding: utf-8 -*-
"""Contenu du site air fryer. Les prix viennent de data/prix.json (relevé daté)."""

SITE = {
    "name": "Airfryer Maroc",
    "tagline": "Air fryer : guides d'achat, prix relevés, cuisine et entretien",
    "domain": "airfryer.tmbtpstudio.com",
    "base": "https://airfryer.tmbtpstudio.com",
    "email": "hello@tmbtpstudio.com",
}

PAGES = []

# ---------------------------------------------------------------- ACCUEIL
PAGES.append(dict(
    slug="index.html",
    path="/",
    kicker="Guides d'achat",
    title="Air fryer au Maroc : lequel acheter selon votre cuisine (2026)",
    h1="Choisir un air fryer au Maroc selon ce que vous cuisinez vraiment",
    description="Capacité, puissance, panier simple ou double : quel air fryer pour une cuisine marocaine, avec des prix relevés en dirhams chez les revendeurs en décembre 2026.",
    date="23 décembre 2026",
    read="6 min",
    meta=False,
    body="""
<p class="lede">Un air fryer n'est pas une friteuse : c'est un petit four à air chaud qui va vite. Ce qui décide à l'usage, ce n'est ni la marque ni le nombre de programmes, c'est la taille du panier, la forme des aliments que vous y mettez, et la facilité à le laver. Cette page tranche avec des prix datés, en dirhams.</p>

<div class="cards">
  <div class="card"><h3>Une à deux personnes</h3><p>Un panier de 3 à 5,5 litres suffit pour des frites, du poulet ou des légumes pour deux : 790 à 1 499 DH selon la marque.</p></div>
  <div class="card"><h3>Trois à cinq personnes</h3><p>Il faut 6 à 8 litres pour cuire un plat entier, un poulet ou des légumes pour toute la table : 1 099 à 1 999 DH.</p></div>
  <div class="card"><h3>Famille, ou deux plats à la fois</h3><p>Un double panier ou un 9 litres permet deux cuissons en parallèle : à partir de 1 399 DH. C'est aussi le plus encombrant.</p></div>
</div>

<h2>La question à se poser avant le budget</h2>
<p>Deux informations décident de tout : le nombre de personnes à table, et la place sur le plan de travail. Un 5 litres posé sur un plan de travail encombré sert moins qu'un 8 litres qu'on sort sans réfléchir, et un 9 litres double panier ne rentre pas dans toutes les cuisines.</p>

{prix_categories}

<h2>Les guides</h2>
<div class="cards">
  <div class="card"><h3><a href="/guides/quel-airfryer-choisir-maroc.html">Quel air fryer choisir</a></h3><p>Capacité, puissance, panier ou tiroir, revêtement : ce qui compte à l'usage et ce qu'on peut ignorer.</p></div>
  <div class="card"><h3><a href="/guides/prix-airfryers-maroc.html">Prix relevés au Maroc</a></h3><p>Seize modèles, leur prix en dirhams, l'enseigne et la date du relevé. Sans prix inventés.</p></div>
  <div class="card"><h3><a href="/guides/airfryer-ou-four.html">Air fryer ou four</a></h3><p>Ce que l'air fryer fait mieux qu'un four, ce qu'il fait moins bien, et quand il ne remplace rien.</p></div>
  <div class="card"><h3><a href="/guides/cuisiner-airfryer.html">Cuisiner à l'air fryer</a></h3><p>Temps, températures, ce qui marche, ce qui rate, et les plats marocains qui s'y prêtent.</p></div>
  <div class="card"><h3><a href="/guides/acheter-airfryer.html">Acheter au Maroc</a></h3><p>Garantie, panier de rechange, revêtement, consommation : la liste avant de payer.</p></div>
</div>

<h2>Dernier relevé de prix</h2>
<p>Notre relevé le plus récent date du <strong>{releve}</strong>. Il couvre les paniers de 3,9 à 9 litres chez Marjane Mall, Electroplanet, Bricoma, Electromall et Electroplus. Les promotions changent vite : chaque ligne porte sa date.</p>
<p><a href="/guides/prix-airfryers-maroc.html">Voir le relevé complet</a></p>

<h2>Comment nous travaillons</h2>
<ul>
  <li><strong>Prix datés.</strong> Chaque montant vient d'une page publique de revendeur marocain, lue à la date indiquée. Nous n'affichons aucun prix que nous n'avons pas vu.</li>
  <li><strong>Pas de classement payant.</strong> Aucun commerçant ne paie pour figurer ici.</li>
  <li><strong>Liens.</strong> Les liens renvoient vers les pages des revendeurs dont nous citons les prix. Aucune commission ne nous est versée aujourd'hui.</li>
</ul>
"""))

# ---------------------------------------------------------------- GUIDE 1
PAGES.append(dict(
    slug="quel-airfryer-choisir-maroc.html",
    path="/guides/quel-airfryer-choisir-maroc.html",
    kicker="Guide d'achat",
    title="Quel air fryer acheter au Maroc ? Le guide par usage (2026)",
    h1="Quel air fryer acheter au Maroc : la décision par usage",
    description="Capacité en litres, puissance, panier simple ou double, revêtement : comment choisir un air fryer au Maroc, avec les prix relevés chez les revendeurs en décembre 2026.",
    date="23 décembre 2026",
    read="9 min",
    body="""
<p class="lede">Les air fryers se ressemblent tous en rayon : un tiroir, une résistance, un panneau digital. Ce qui les sépare à l'usage tient à quatre choses : la capacité réelle, la puissance, la forme du panier et la qualité du revêtement. Les prix relevés au Maroc vont de 499 à 1 999 DH.</p>

<h2>1. La capacité, en litres utiles</h2>
<ul>
  <li><strong>3 à 4 litres</strong> : une à deux personnes. Des frites pour deux, deux cuisses de poulet, des légumes.</li>
  <li><strong>5 à 5,5 litres</strong> : le format le plus vendu. Deux à trois personnes, ou deux personnes qui cuisinent des plats entiers.</li>
  <li><strong>6 à 8 litres</strong> : trois à cinq personnes. Un poulet entier, un plat de légumes pour la table.</li>
  <li><strong>9 litres et plus, ou double panier</strong> : deux cuissons en même temps, ou une grande famille.</li>
</ul>
<p>Attention à une règle simple : on ne remplit pas un air fryer à ras bord. L'air doit circuler, sinon le dessus cuit et le dessous reste mou. Un panier de 8 litres rempli à moitié cuit mieux qu'un 5 litres plein.</p>

<h2>2. La puissance</h2>
<p>La plupart des modèles relevés au Maroc sont entre 1 400 et 1 800 W. Plus la puissance est élevée, plus la montée en température est rapide, ce qui compte pour les aliments croustillants. En dessous de 1 400 W, les temps de cuisson s'allongent et le croustillant est moins net.</p>
<p>La puissance ne veut pas dire consommation permanente : l'appareil régule. Un 1 700 W qui tourne vingt minutes consomme moins qu'un four électrique qui chauffe une heure pour la même quantité.</p>

<h2>3. Panier simple, double panier, ou four</h2>
<p>Le panier simple, c'est un tiroir qu'on sort et qu'on lave. Le double panier sépare deux zones, avec deux températures et deux minuteries : pratique pour cuire des frites et du poulet en même temps, plus encombrant et plus cher.</p>
<p>Les modèles « four » (à porte, avec grilles) ressemblent à un mini-four : plus de volume, mais un nettoyage plus long et un encombrement plus important. Pour une cuisine marocaine où l'on cuira surtout des frites, du poulet, du poisson et des légumes, le tiroir reste le plus simple.</p>

<h2>4. Le revêtement et le nettoyage</h2>
<p>Presque tous les paniers sont antiadhésifs. Deux points à vérifier avant d'acheter :</p>
<ul>
  <li><strong>Le panier et la grille vont-ils au lave-vaisselle ?</strong> C'est écrit sur la fiche, et cela change la vie au quotidien.</li>
  <li><strong>Le panier se démonte-t-il ?</strong> Sur beaucoup de modèles, la grille se retire du tiroir, ce qui permet de laver les deux séparément.</li>
</ul>
<p>Un revêtement qui s'écaille rend l'appareil désagréable : les aliments accrochent et il faut racheter un panier, quand il existe encore. C'est le point faible de tous les air fryers, quel que soit le prix.</p>

<h2>5. Ce qu'on peut ignorer</h2>
<ul>
  <li>Le nombre de programmes préréglés : huit ou douze, on finit par utiliser température et minuteur à la main.</li>
  <li>L'écran tactile : joli, mais un bouton rotatif fait le même travail.</li>
  <li>Les recettes fournies : elles sont génériques et se trouvent partout.</li>
  <li>Le « sans huile » du marketing : un filet d'huile reste nécessaire pour que ça dore, et c'est très peu.</li>
</ul>

<h2>6. Le bruit, l'odeur et la place</h2>
<p>Trois choses que les fiches ne disent pas et qui décident du quotidien.</p>
<p><strong>Le bruit.</strong> Un air fryer souffle : comptez 55 à 65 dB selon les modèles, ce qui s'entend dans un salon mais reste supportable. Si vous cuisinez le soir dans un appartement, c'est un critère réel.</p>
<p><strong>L'odeur.</strong> Un appareil neuf dégage une odeur de plastique chauffé les deux ou trois premières utilisations. C'est normal et ça disparaît. En revanche, une odeur persistante de brûlé après plusieurs mois signale un dépôt de graisse sur la résistance.</p>
<p><strong>La place.</strong> Un air fryer a besoin d'air derrière et au-dessus : comptez 10 à 15 cm de dégagement. Posé contre un mur ou sous un placard, il évacue mal la chaleur et cuit moins bien. C'est la cause la plus fréquente des appareils qui « marchent moins bien » après quelques semaines.</p>

<h2>7. La grille, l'accessoire qui change l'usage</h2>
<p>Une grille supplémentaire, posée au-dessus de la première, permet de cuire deux étages : des légumes en dessous, une viande au-dessus. Cela double la capacité utile sans changer d'appareil, pour quelques dizaines de dirhams. Vérifiez qu'elle existe pour votre modèle avant d'acheter : toutes les marques ne la vendent pas séparément.</p>
<p>Une plaque de silicone perforée évite que les petits morceaux tombent à travers la grille et facilite le lavage. Ce sont deux accessoires peu coûteux qui rendent l'appareil plus agréable, sans changer la cuisson.</p>

<h2>8. Combien ça coûte, en dirhams</h2>
<p>Les modèles compacts relevés le 23 décembre 2026 vont de 499 DH (Mellerware en promotion) à 1 499 DH (AEG 5 litres). Les formats familiaux de 6 à 8 litres vont de 1 099 à 1 999 DH. Le seul double panier relevé, un Taurus 9 litres, était à 1 399 DH au lieu de 2 399 DH.</p>

<h2>7. Avant de payer, cinq vérifications</h2>
<ol>
  <li>La capacité correspond-elle au nombre de personnes, avec la marge d'air nécessaire ?</li>
  <li>Le panier et la grille passent-ils au lave-vaisselle ?</li>
  <li>La puissance est-elle d'au moins 1 400 W ?</li>
  <li>Un panier de rechange est-il vendu au Maroc, et à quel prix ?</li>
  <li>Le prix affiché est-il celui du jour ? Sur ce rayon, les remises de 16 à 50 % sont courantes.</li>
</ol>

<div class="note">
<strong>Notre règle</strong>
Aucun prix de cette page n'est estimé. Chaque montant vient d'une fiche de revendeur marocain lue le 23 décembre 2026, et la date est indiquée sur la page de relevé.
</div>
"""))

# ---------------------------------------------------------------- GUIDE 2
PAGES.append(dict(
    slug="prix-airfryers-maroc.html",
    path="/guides/prix-airfryers-maroc.html",
    kicker="Relevé de prix",
    title="Prix des air fryers au Maroc : relevé daté de décembre 2026",
    h1="Prix des air fryers au Maroc, relevé du 23 décembre 2026",
    description="Seize air fryers avec leur prix en dirhams, l'enseigne et la date du relevé : compacts, familiaux et double panier chez Marjane Mall, Electroplanet, Bricoma, Electromall et Electroplus.",
    date="23 décembre 2026",
    read="5 min",
    body="""
<p class="lede">Ce relevé a été fait le 23 décembre 2026 sur les fiches publiques de cinq revendeurs marocains. Il ne prétend pas être exhaustif : il donne des points de repère réels, avec l'enseigne et la date, pour situer un modèle avant de commander. Les prix barrés sont ceux affichés avant remise sur la même fiche.</p>

{prix_table}

<h2>Ce que disent ces chiffres</h2>
<p><strong>De 499 à 1 030 DH</strong>, on trouve les compacts de 3,9 à 5,5 litres, de marques courantes (Echolink, Beko, Techwood, Haier, MGS, Mellerware). C'est le segment qui couvre le besoin d'un couple ou d'une petite famille.</p>
<p><strong>De 1 099 à 1 999 DH</strong>, les formats familiaux de 6 à 8 litres, en Revolution, Elexia, Lexical, Deutshman, Hisense, Kenwood et Taurus. Un 8 litres se situe autour de 1 100 à 1 500 DH ; le Kenwood 7 litres relevé à 1 899 DH est le plus cher de la catégorie.</p>
<p><strong>Les remises sont réelles mais ponctuelles.</strong> Le Mellerware relevé à 499 DH était affiché à 999 DH, le Taurus Duo 9 litres à 1 399 DH au lieu de 2 399 DH. Ces prix changent d'un jour à l'autre : la date du relevé est là pour ça.</p>

<h2>Ce que le prix ne dit pas</h2>
<p>Deux appareils au même prix peuvent différer sur trois points invisibles dans ce tableau : la qualité du revêtement antiadhésif, la présence d'une grille amovible, et la disponibilité d'un panier de rechange au Maroc. Un air fryer à 790 DH dont le panier ne se remplace pas durera moins qu'un 999 DH dont le panier se trouve en pièce détachée.</p>

<h2>Ce qu'il faut ajouter au budget</h2>
<p>Rien d'obligatoire : l'appareil fonctionne seul. Mais prévoyez une plaque de cuisson en silicone ou du papier sulfurisé spécial air fryer si vous ne voulez pas laver le panier à chaque usage, et éventuellement une grille supplémentaire pour cuire deux étages.</p>

<h2>Trois profils, trois budgets</h2>
<p><strong>Le couple en appartement</strong> : un compact de 5 litres entre 790 et 1 030 DH couvre l'essentiel. Inutile de payer un 8 litres qui prendra la moitié du plan de travail.</p>
<p><strong>La famille de quatre</strong> : un 6 à 8 litres entre 1 099 et 1 500 DH. C'est le segment où l'écart de prix se justifie le plus, parce que la capacité change vraiment l'usage.</p>
<p><strong>La grande famille ou les deux plats simultanés</strong> : un double panier de 9 litres, relevé à 1 399 DH en promotion. C'est le plus encombrant et le plus lourd à laver, mais il évite de faire deux fournées.</p>

<h2>Ce que coûte vraiment l'usage</h2>
<p>Un air fryer de 1 700 W qui tourne vingt minutes consomme environ 0,5 kWh. À raison de quatre cuissons par semaine, cela reste modeste sur la facture. Le vrai coût, sur trois ans, c'est le remplacement éventuel du panier quand le revêtement s'écaille, et c'est là que le prix d'achat le plus bas peut coûter cher.</p>
<p>Un modèle à 499 DH dont le panier ne se remplace pas durera ce que durera le revêtement. Un modèle à 999 DH dont le panier se vend au Maroc peut tenir deux fois plus longtemps. C'est le seul calcul qui compte au-delà de la première semaine.</p>

<h2>Où acheter, selon ce que vous cherchez</h2>
<p>Les grandes surfaces et Marjane Mall couvrent l'entrée et le milieu de gamme, avec des promotions fréquentes et un retrait possible. Les enseignes spécialisées en électroménager (Electroplanet, Electroplus) portent les marques établies et les modèles familiaux. Les boutiques en ligne plus petites (Electromall, Amkoy) sont souvent les moins chères sur les marques internationales, avec un service après-vente plus léger.</p>
<p>Si vous achetez en ligne, vérifiez que la fiche indique la capacité, la puissance et la garantie. Une fiche qui ne donne que la capacité en litres n'est pas une fiche sérieuse.</p>

<div class="note">
<strong>Comment lire ce tableau</strong>
Chaque ligne porte l'enseigne et la date du relevé. Un prix sans date ne vaut rien : sur ce rayon, les promotions changent d'une semaine à l'autre.
</div>
"""))
# ---------------------------------------------------------------- GUIDE 3
PAGES.append(dict(
    slug="airfryer-ou-four.html",
    path="/guides/airfryer-ou-four.html",
    kicker="Décision",
    title="Air fryer ou four électrique ? Ce que chacun fait vraiment",
    h1="Air fryer ou four : ce que chacun fait vraiment",
    description="Air fryer ou four électrique : la décision selon ce que vous cuisinez, la place disponible et le budget, avec les prix relevés au Maroc en décembre 2026.",
    date="23 décembre 2026",
    read="7 min",
    body="""
<p class="lede">Un air fryer ne remplace pas un four, et un four ne remplace pas un air fryer. Les deux cuisent à air chaud ; la différence est la taille de l'enceinte, la vitesse de montée en température, et la place que l'appareil prend sur le plan de travail. Voici comment trancher.</p>

<h2>Ce que l'air fryer fait mieux</h2>
<ul>
  <li><strong>La vitesse.</strong> Une petite enceinte chauffe en deux ou trois minutes. Des frites maison sont prêtes en 15 à 20 minutes, sans préchauffage long.</li>
  <li><strong>Le croustillant.</strong> L'air circule vite autour des aliments et sèche la surface : c'est ce qui donne l'effet frit sans bain d'huile.</li>
  <li><strong>La consommation.</strong> Chauffer 5 litres d'air pendant 20 minutes coûte moins que chauffer 60 litres pendant une heure.</li>
  <li><strong>Le ramassage.</strong> Un tiroir qui va au lave-vaisselle se nettoie plus vite qu'une lèchefrite et deux grilles.</li>
</ul>

<h2>Ce que le four fait mieux</h2>
<ul>
  <li><strong>Le volume.</strong> Un plat de msemen, un tajine, un gâteau, une plaque de biscuits : tout ce qui est large ne rentre pas dans un tiroir.</li>
  <li><strong>La cuisson longue.</strong> Un rôti d'une heure et demie, un pain, une pâtisserie : le four tient la température sur la durée, l'air fryer sèche.</li>
  <li><strong>Plusieurs plats à la fois.</strong> Deux grilles, c'est deux niveaux ; un tiroir, c'est une couche.</li>
  <li><strong>La pâte liquide.</strong> Un appareil à air chaud souffle la pâte à gâteau : un air fryer ne fait pas de gâteau à pâte coulante.</li>
</ul>

<h2>Trois cas, trois réponses</h2>
<h3>Vous avez déjà un four qui marche</h3>
<p>L'air fryer est un complément, pas un remplacement : il prend la place du four pour les frites, le poulet, le poisson et les légumes du quotidien, et il évite de chauffer le grand four pour une petite quantité. Un compact de 5 litres entre 790 et 1 499 DH suffit.</p>
<h3>Vous n'avez pas de four, et une petite cuisine</h3>
<p>L'air fryer peut devenir l'appareil principal pour tout ce qui est rôti, grillé et croustillant, à condition d'accepter de ne pas faire de gâteaux ni de grandes plaques. Un 8 litres entre 1 099 et 1 999 DH est alors plus polyvalent qu'un 5 litres.</p>
<h3>Vous cuisinez pour cinq personnes ou plus</h3>
<p>Aucun air fryer ne remplace un four pour la famille. Le double panier de 9 litres, relevé à 1 399 DH, aide pour deux cuissons simultanées, mais il ne cuit pas un plat large. Le four reste l'appareil principal, l'air fryer l'appoint.</p>

<h2>Le cas de la cuisine marocaine</h2>
<p>Trois plats reviennent souvent dans les foyers marocains, et ils ne se comportent pas de la même façon dans un air fryer.</p>
<p><strong>Le poulet mariné</strong> (chermoula, citron, épices) est le cas idéal : morceaux de taille moyenne, surface plutôt sèche, un peu de gras. 25 à 30 minutes à 190 °C donnent une peau dorée sans bain d'huile.</p>
<p><strong>Les sardines farcies</strong> fonctionnent bien aussi, à condition de les sécher et de les huiler légèrement : 10 à 12 minutes à 200 °C. Elles ne doivent pas se chevaucher, sinon elles cuisent à la vapeur.</p>
<p><strong>Le tajine</strong>, en revanche, n'a rien à faire dans un air fryer : la cuisson lente avec liquide est l'inverse de ce que l'appareil sait faire. Un tajine demande une cocotte, sur feu doux ou au four. C'est le malentendu le plus courant : l'air fryer n'est pas un four à tout faire, c'est un appareil à croustillant.</p>
<p><strong>Le msemen et les crêpes</strong> demandent une pâte étalée sur une surface chaude, pas un flux d'air : là encore, la poêle reste indispensable.</p>

<h2>Le piège du « ça remplace tout »</h2>
<p>Les fiches produit promettent souvent de tout faire : frire, griller, rôtir, cuire au four, décongeler. En pratique, un air fryer excelle sur les aliments secs et de taille moyenne, et déçoit sur les pâtes liquides, les grosses pièces, et tout ce qui demande une longue cuisson à température stable.</p>
<p>La bonne question n'est donc pas « est-ce que ça remplace le four », mais « combien de fois par semaine est-ce que je cuisinerai quelque chose qui tient dans un tiroir de 5 litres ». Si la réponse est trois fois ou plus, l'appareil se rentabilise en confort.</p>

<h2>Le cas du réchauffage et des restes</h2>
<p>C'est un usage qu'on oublie et qui justifie souvent l'achat : réchauffer une pizza, des bricks, du pain ou un reste de poulet. En trois à cinq minutes, l'air fryer redonne du croustillant là où un micro-ondes ramollit. Pour un reste de riz ou un plat en sauce, en revanche, le micro-ondes reste plus adapté : l'air fryer dessèche.</p>
<p>Si votre usage principal est de réchauffer des plats liquides ou du riz, l'appareil ne vous servira pas. Si c'est de rendre du croustillant à des aliments panés ou frits, il le fait mieux qu'un four, plus vite et sans préchauffage long.</p>

<h2>Combien de temps pour amortir la dépense</h2>
<p>Un air fryer de 5 litres à 999 DH remplace, disons, une chauffe de four par semaine. La différence de consommation est réelle mais modeste : quelques centaines de dirhams par an au mieux. L'achat ne s'amortit donc pas en argent, il s'amortit en temps et en confort : moins de préchauffage, moins de vaisselle, des cuissons plus rapides pour de petites quantités.</p>
<p>C'est un point à assumer : ce n'est pas un appareil qui fait économiser, c'est un appareil qui fait gagner du temps. Le four reste nécessaire pour tout ce qui est large ou long.</p>

<div class="note">
<strong>Le calcul en une ligne</strong>
Un air fryer de 5 litres à 999 DH, utilisé trois fois par semaine, remplace une chauffe de four par semaine. Si le four reste indispensable pour le reste, c'est un achat de confort, pas d'économie.
</div>
"""))

# ---------------------------------------------------------------- GUIDE 4
PAGES.append(dict(
    slug="cuisiner-airfryer.html",
    path="/guides/cuisiner-airfryer.html",
    kicker="Cuisine",
    title="Cuisiner à l'air fryer : temps, températures et ce qui rate",
    h1="Cuisiner à l'air fryer : ce qui marche, ce qui rate",
    description="Temps et températures à l'air fryer, les erreurs qui rendent les aliments mous, et les plats marocains qui s'y prêtent vraiment.",
    date="23 décembre 2026",
    read="8 min",
    body="""
<p class="lede">Un air fryer réussit ce qu'on lui donne quand on respecte trois règles : ne pas surcharger le panier, sécher la surface des aliments, et secouer à mi-cuisson. Presque tous les échecs viennent de là, pas de l'appareil.</p>

<h2>1. Les trois règles</h2>
<ul>
  <li><strong>Une seule couche.</strong> Les aliments se touchent à peine. Deux couches superposées cuisent inégalement : le dessus brunit, le dessous reste tendre.</li>
  <li><strong>Sec avant d'entrer.</strong> Épongez la viande et le poisson, séchez les légumes lavés. L'humidité crée de la vapeur, et la vapeur ramollit au lieu de dorer.</li>
  <li><strong>Secouer à mi-cuisson.</strong> Le panier sort, on secoue, on remet. C'est ce qui uniformise la cuisson.</li>
</ul>

<h2>2. Un filet d'huile, pas plus</h2>
<p>Un air fryer n'a pas besoin d'un bain d'huile, mais il en faut un peu : une cuillère à soupe pour 500 g de frites, en mélangeant avant. Sans huile du tout, les légumes sèchent et les aliments panés ne dorent pas.</p>
<p>Les sprays d'huile sont pratiques, mais certains contiennent des agents propulsants qui abîment le revêtement antiadhésif à la longue. Une huile versée et mélangée dans un saladier est plus sûre pour l'appareil.</p>

<h2>3. Des repères de temps</h2>
<p>Les temps varient selon l'appareil et l'épaisseur des morceaux, mais ces ordres de grandeur sont fiables :</p>
<ul>
  <li><strong>Frites maison</strong> (bâtonnets de 1 cm, trempées et séchées) : 18 à 22 minutes à 200 °C, en secouant deux fois.</li>
  <li><strong>Cuisses de poulet</strong> : 25 à 30 minutes à 190 °C.</li>
  <li><strong>Filets de poisson panés</strong> : 10 à 12 minutes à 200 °C.</li>
  <li><strong>Légumes en morceaux</strong> (courgettes, poivrons, aubergine) : 12 à 15 minutes à 190 °C.</li>
  <li><strong>Pommes de terre en quartiers</strong> : 20 à 25 minutes à 190 °C.</li>
</ul>
<p>Préchauffez trois minutes : cela change le résultat sur les aliments panés et les frites.</p>

<h2>4. Ce qui marche très bien</h2>
<p>Le poulet mariné (avec un peu d'huile et d'épices), les sardines farcies, les filets de poisson panés, les légumes rôtis, les pommes de terre, le pain réchauffé, les keftas, les brochettes, les bricks et les feuilletés. Tout ce qui est petit, sec en surface et assez gras pour ne pas dessécher.</p>

<h2>5. Ce qui rate</h2>
<ul>
  <li><strong>La pâte liquide</strong> (gâteau, msemen non cuit, crêpe) : l'air chaud la soulève et la projette sur la résistance.</li>
  <li><strong>Le fromage râpé en surface</strong> : il s'envole et brûle sur la résistance. Mettez-le sous l'aliment ou à la fin.</li>
  <li><strong>Les grosses pièces épaisses</strong> (un rôti de 1,5 kg) : l'extérieur brunit avant que le centre soit cuit.</li>
  <li><strong>Les aliments très humides</strong> : ils cuisent à la vapeur et ressortent mous.</li>
  <li><strong>Le panier trop plein</strong> : la cause numéro un des déceptions.</li>
</ul>

<h2>6. Trois réglages qui reviennent souvent</h2>
<p>Au-delà des temps de cuisson, trois réglages évitent la plupart des ratés :</p>
<ul>
  <li><strong>Préchauffer trois minutes</strong> avant les aliments panés et les frites. Le choc de chaleur est ce qui crée le croustillant.</li>
  <li><strong>Baisser de 10 °C</strong> quand vous adaptez une recette de four classique : l'air chaud d'un air fryer est plus agressif et brunit plus vite.</li>
  <li><strong>Ajouter deux à trois minutes</strong> quand le panier est bien rempli, sans augmenter la température : monter la température brûle l'extérieur avant que le centre soit cuit.</li>
</ul>

<h2>7. Nettoyer entre deux plats</h2>
<p>Si vous enchaînez deux cuissons, inutile de laver le panier à fond : videz les miettes, essuyez le fond avec un papier absorbant, et remettez. Ce qui reste d'une cuisson à l'autre, ce sont les résidus secs qui brûlent et donnent un goût amer.</p>
<p>En revanche, après une viande marinée ou du poisson, un rinçage rapide s'impose : les sucs et l'huile brûlent vite au deuxième passage et la fumée envahit la cuisine.</p>

<h2>8. Cinq erreurs de débutant</h2>
<ol>
  <li><strong>Remplir le panier à ras bord.</strong> L'air ne circule plus et tout cuit à la vapeur.</li>
  <li><strong>Ne pas préchauffer.</strong> Trois minutes font la différence sur les aliments panés et les frites.</li>
  <li><strong>Mettre du fromage râpé sur le dessus.</strong> Il s'envole et brûle sur la résistance.</li>
  <li><strong>Cuire une pâte liquide.</strong> Un gâteau ou un msemen coulant ne fonctionne pas.</li>
  <li><strong>Laver le panier brûlant à l'eau froide.</strong> Le revêtement se décolle, et c'est irréversible.</li>
</ol>

<h2>9. L'entretien, en trois gestes</h2>
<p>Vider et laver le panier après chaque usage, laisser refroidir avant de le plonger dans l'eau (un choc thermique voile le revêtement), et essuyer la résistance avec un chiffon doux quand elle est froide. Ne jamais gratter le panier avec de la paille de fer : c'est ce qui l'abîme le plus vite.</p>
<p>Si le panier commence à accrocher malgré un lavage correct, le revêtement est usé : vérifiez le prix d'un panier de rechange avant de racheter un appareil.</p>

<h2>7. La consommation, en ordre de grandeur</h2>
<p>Un air fryer de 1 700 W qui tourne 20 minutes consomme environ 0,5 kWh. Un four de 2 500 W qui chauffe 55 minutes pour la même quantité en consomme plus du double. L'économie est réelle, mais elle porte sur des petites quantités : c'est un appareil de tous les jours, pas de grande tablée.</p>

<div class="note">
<strong>Le test en une minute</strong>
Si vos frites ressortent molles, ce n'est presque jamais la puissance : c'est le panier trop plein, les pommes de terre mal séchées, ou l'absence de secousse à mi-cuisson.
</div>
"""))

# ---------------------------------------------------------------- GUIDE 5
PAGES.append(dict(
    slug="acheter-airfryer.html",
    path="/guides/acheter-airfryer.html",
    kicker="Acheter",
    title="Acheter un air fryer au Maroc : garantie, panier, sécurité",
    h1="Acheter un air fryer au Maroc : la liste avant de payer",
    description="Garantie, panier de rechange, revêtement, consommation et sécurité : ce qu'il faut vérifier avant d'acheter un air fryer au Maroc.",
    date="23 décembre 2026",
    read="7 min",
    body="""
<p class="lede">Un air fryer est un appareil simple : une résistance, un ventilateur, un tiroir. Ce qui décide de sa durée de vie, c'est le revêtement du panier et la disponibilité des pièces. Voici ce qu'il faut vérifier avant de payer.</p>

<h2>1. Le panier et le revêtement</h2>
<p>C'est la pièce qui s'use en premier. Trois questions à poser avant l'achat : le panier est-il amovible, passe-t-il au lave-vaisselle, et se vend-il séparément au Maroc ? Un appareil dont le panier ne se remplace pas est un appareil jetable, même à 1 499 DH.</p>
<p>Évitez de laver le panier chaud sous l'eau froide : le choc thermique décolle le revêtement. Laissez-le tiédir.</p>

<h2>2. La garantie et le service</h2>
<p>Demandez où se fait la réparation, pas seulement combien de temps dure la garantie. Sur ces appareils, les pannes courantes sont le thermostat, la résistance et le ventilateur : un service au Maroc les répare, une garantie qui exige un envoi à l'étranger ne sert à rien.</p>
<p>Gardez la facture : elle porte le numéro de série et c'est elle qui déclenche la garantie.</p>

<h2>3. La sécurité</h2>
<ul>
  <li><strong>Arrêt automatique</strong> quand on sort le tiroir : indispensable, et présent sur la plupart des modèles.</li>
  <li><strong>Poignée froide</strong> : un tiroir brûlant sans poignée isolée est un accident qui attend.</li>
  <li><strong>Pieds stables et dégagement</strong> : l'appareil souffle de l'air chaud à l'arrière, il ne doit pas être collé au mur ni sous un placard.</li>
  <li><strong>Cordon court</strong> : c'est volontaire, pour éviter qu'on tire dessus. Ne le branchez pas sur une multiprise surchargée.</li>
</ul>

<h2>4. La consommation et la puissance</h2>
<p>Les modèles relevés au Maroc sont entre 1 400 et 1 800 W, ce qui correspond à 0,4 à 0,6 kWh pour une cuisson de 20 minutes. C'est peu comparé à un four, mais c'est un appareil qui tire sur une prise : évitez de le brancher en même temps qu'une bouilloire ou un fer à repasser sur le même circuit.</p>

<h2>5. Les promotions</h2>
<p>Sur ce rayon, les remises de 16 à 50 % sont courantes : plusieurs modèles relevés le 23 décembre 2026 affichaient une réduction de 41 à 50 %. Deux règles : comparez le prix final, pas le pourcentage, et vérifiez que le modèle n'est pas une fin de série dont le panier ne sera plus produit.</p>

<h2>6. Livraison ou retrait</h2>
<p>Un air fryer est volumineux et fragile au niveau du panier. Le retrait en magasin permet de vérifier le carton avant de partir. En livraison, vérifiez le délai et le transporteur : un panier fêlé à la réception est un échange qui prend des semaines.</p>

<h2>7. Ce que coûte un air fryer sur trois ans</h2>
<p>Le prix d'achat n'est pas le coût complet. Sur trois ans, trois postes comptent : l'électricité, le panier, et le remplacement éventuel.</p>
<p><strong>L'électricité</strong> : une cuisson de 20 minutes à 1 700 W consomme environ 0,5 kWh. À raison de quatre cuissons par semaine, cela représente environ 100 kWh par an, soit l'équivalent d'un mois de veille de plusieurs appareils. Ce n'est pas ce qui pèse.</p>
<p><strong>Le panier</strong> : c'est le poste qui décide. Un panier de rechange coûte souvent le tiers du prix de l'appareil, quand il existe. Sur un appareil à 799 DH dont le panier ne se vend pas, une griffe profonde dans le revêtement condamne l'appareil entier.</p>
<p><strong>Le remplacement</strong> : un air fryer utilisé quatre fois par semaine tient en général trois à cinq ans, selon la qualité du revêtement et le soin au lavage. C'est la raison pour laquelle il vaut mieux un 999 DH dont les pièces se trouvent qu'un 1 499 DH introuvable dans deux ans.</p>

<h2>8. Le bruit et la place, à vérifier avant</h2>
<p>Un air fryer souffle entre 55 et 65 dB : ce n'est pas un appareil silencieux. En appartement, cela s'entend depuis la pièce voisine. Si vous cuisinez tard, écoutez-le en magasin ou vérifiez les avis sur le bruit du modèle précis, pas sur la marque en général.</p>
<p>Prévoyez aussi 10 à 15 cm de dégagement derrière et au-dessus : l'appareil évacue de l'air chaud par l'arrière. Coincé contre un mur ou sous un placard, il chauffe plus, cuit moins bien et vieillit plus vite.</p>

<h2>9. Ce qu'il faut garder de la boîte</h2>
<p>La facture, la notice et le carton pendant la durée de la garantie. Sur ces appareils, une panne de thermostat ou de résistance dans les six premiers mois est fréquente, et un échange se fait plus facilement avec l'emballage d'origine. Notez aussi la référence exacte du modèle : c'est elle qui permet de commander un panier de rechange deux ans plus tard.</p>

<h2>10. La liste courte</h2>
<ol>
  <li>Le panier est-il amovible, lavable au lave-vaisselle, et vendu séparément au Maroc ?</li>
  <li>La capacité correspond-elle au nombre de personnes à table ?</li>
  <li>La puissance est-elle d'au moins 1 400 W ?</li>
  <li>Où se fait la réparation, et sous quelle garantie ?</li>
  <li>L'appareil a-t-il un arrêt automatique et une poignée froide ?</li>
  <li>Le prix affiché est-il celui du jour, avec facture ?</li>
</ol>

<div class="note">
<strong>Notre règle</strong>
Nous ne citons que des prix vus sur des fiches de revendeurs marocains, avec la date. Si un modèle n'est plus vendu, la date vous dit de quand datait l'information.
</div>
"""))

# ---------------------------------------------------------------- À PROPOS
PAGES.append(dict(
    slug="a-propos.html",
    path="/a-propos.html",
    kicker="À propos",
    title="À propos d'Airfryer Maroc",
    h1="À propos d'Airfryer Maroc",
    description="Qui publie Airfryer Maroc, comment les prix sont relevés, et pourquoi aucun commerçant ne paie pour figurer dans nos pages.",
    date="23 décembre 2026",
    read="2 min",
    meta=False,
    body="""
<p class="lede">Airfryer Maroc est un site indépendant publié par TMBTP Studio, au Maroc. Il explique comment choisir et utiliser un air fryer, avec des prix relevés en dirhams et datés.</p>

<h2>Pourquoi ce site</h2>
<p>Les fiches produit des revendeurs marocains donnent la capacité, la puissance et le prix. Elles ne disent pas ce qui rentre vraiment dans un panier de 5 litres, ni pourquoi les frites ressortent molles. Ces pages répondent à ces questions, dans l'ordre où elles se posent : choisir, comparer les prix, cuisiner, acheter.</p>

<h2>Comment les prix sont relevés</h2>
<ul>
  <li>Chaque prix vient d'une page publique de revendeur marocain, lue à la date indiquée sur la ligne.</li>
  <li>Nous ne publions pas de prix estimé, ni de fourchette sans source.</li>
  <li>Les remises affichées par un revendeur sont reprises telles quelles, avec le prix barré d'origine.</li>
  <li>Un prix peut changer le lendemain : la date du relevé est là pour que vous sachiez de quand date l'information.</li>
</ul>

<h2>Indépendance</h2>
<p>Aucun commerçant ne paie pour figurer dans nos pages, et aucun classement n'est vendu. Les liens sortants renvoient vers les fiches des revendeurs dont nous citons les prix. Aujourd'hui, aucune commission ne nous est versée sur ces liens ; si cela change, la mention sera mise à jour sur chaque page concernée, et le pied de page le dira clairement.</p>

<h2>Corrections</h2>
<p>Si un prix, un modèle ou une information technique est faux ou périmé, écrivez-nous : <a href="mailto:hello@tmbtpstudio.com">hello@tmbtpstudio.com</a>. Nous corrigeons et nous indiquons la date de la correction.</p>
"""))

# ---------------------------------------------------------------- CONTACT
PAGES.append(dict(
    slug="contact.html",
    path="/contact.html",
    kicker="Contact",
    title="Contacter Airfryer Maroc",
    h1="Contacter Airfryer Maroc",
    description="Écrire à la rédaction d'Airfryer Maroc : questions sur un guide, correction d'un prix, suggestion de sujet.",
    date="23 décembre 2026",
    read="1 min",
    meta=False,
    body="""
<p class="lede">Une seule adresse pour tout : <a href="mailto:hello@tmbtpstudio.com">hello@tmbtpstudio.com</a>.</p>

<h2>Ce à quoi nous répondons</h2>
<ul>
  <li>Une erreur de prix ou une fiche qui a changé.</li>
  <li>Une question sur un guide, un modèle cité, un temps de cuisson.</li>
  <li>Une suggestion de sujet à traiter.</li>
</ul>

<h2>Ce que nous ne faisons pas</h2>
<ul>
  <li>Nous ne vendons pas d'air fryers et nous ne prenons pas de commandes.</li>
  <li>Nous ne réparons pas d'appareils : adressez-vous au revendeur ou au fabricant.</li>
  <li>Nous ne donnons pas de diagnostic à distance sur un appareil qui fait des étincelles ou de la fumée : débranchez-le et faites-le voir.</li>
</ul>

<p class="small">Délai de réponse habituel : quelques jours ouvrés.</p>
"""))

# ---------------------------------------------------------------- CONFIDENTIALITÉ
PAGES.append(dict(
    slug="confidentialite.html",
    path="/confidentialite.html",
    kicker="Confidentialité",
    title="Confidentialité et cookies — Airfryer Maroc",
    h1="Confidentialité et cookies",
    description="Quelles données ce site collecte, quels cookies il utilise, ce qu'il en est de la publicité et des liens vers les revendeurs.",
    date="23 décembre 2026",
    read="3 min",
    meta=False,
    body="""
<p class="lede">Ce site est un site de contenu statique. Il n'a pas de compte utilisateur, pas de formulaire, pas de newsletter, et il ne vous demande aucune donnée personnelle pour être lu.</p>

<h2>Qui est responsable</h2>
<p>Le site airfryer.tmbtpstudio.com est publié par TMBTP Studio. Pour toute question relative à ces données : <a href="mailto:hello@tmbtpstudio.com">hello@tmbtpstudio.com</a>.</p>

<h2>Données techniques</h2>
<p>Le site est hébergé par GitHub Pages. Comme tout hébergeur, celui-ci reçoit les requêtes nécessaires à l'affichage des pages (adresse IP, type de navigateur, page demandée) et les conserve selon sa propre politique de confidentialité. Nous n'avons pas accès à ces journaux pour identifier des visiteurs.</p>

<h2>Cookies</h2>
<p>Aujourd'hui, ce site ne pose pas de cookie publicitaire ni de cookie de mesure d'audience, et n'utilise pas d'outil d'analyse tiers. Si cela change, cette page sera mise à jour avant la mise en service, avec la liste des cookies et la façon de les refuser.</p>

<h2>Publicité</h2>
<p>Ce site n'affiche pas de publicité à ce jour. S'il en affiche à l'avenir, ce sera très probablement via Google AdSense, et voici ce qu'il faudra savoir :</p>
<ul>
  <li>Google et ses partenaires utilisent des cookies pour diffuser des annonces en fonction de vos visites antérieures sur ce site ou sur d'autres sites.</li>
  <li>La publicité personnalisée peut être désactivée dans les <a href="https://www.google.com/settings/ads" rel="nofollow noopener" target="_blank">paramètres des annonces Google</a>.</li>
  <li>Vous pouvez aussi gérer les cookies des annonceurs partenaires via <a href="https://www.aboutads.info/choices/" rel="nofollow noopener" target="_blank">aboutads.info</a>.</li>
</ul>

<h2>Liens vers les revendeurs</h2>
<p>Nos pages citent des prix relevés sur des sites de revendeurs marocains et renvoient vers leurs fiches. Une fois sur ces sites, ce sont leurs politiques de confidentialité et leurs cookies qui s'appliquent. Nous n'avons aucun accès aux données que vous y saisissez.</p>

<h2>Affiliation</h2>
<p>Aujourd'hui, aucun lien de ce site ne nous verse de commission. Si un programme d'affiliation est mis en place, les pages concernées le mentionneront explicitement, et le pied de page aussi. Cette mention ne changera pas nos relevés de prix : un modèle n'entre pas dans un guide parce qu'il rapporte.</p>

<h2>Vos droits</h2>
<p>Nous ne détenons pas de fichier de visiteurs. Pour toute demande liée à des données qui nous auraient été transmises par courriel, écrivez à <a href="mailto:hello@tmbtpstudio.com">hello@tmbtpstudio.com</a>.</p>

<p class="small">Dernière mise à jour : 23 décembre 2026.</p>
"""))
