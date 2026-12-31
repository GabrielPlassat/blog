---
layout: post
title: "Quand la clé de la voiture devient une équation"
date: 2026-12-31
source: blog
source_name: "Blog"
tags: ["cybersécurité", "automobile", "véhicule autonome", "véhicules intermédiaires", "NIS2", "souveraineté", "Europe"]
theme: "Stratégies numériques"
---

*Washington demande d’abandonner en urgence une partie des mathématiques qui protègent nos échanges numériques. La voiture connectée en dépend, la voiture "à délégation de conduite" encore plus. Et si la meilleure protection consistait d’abord à avoir moins de choses à protéger ?*

## Une note américaine, la veille du réveillon

Le 30 décembre 2026, cinq organismes américains, dont la NSA et le NIST, ont publié [**une note commune**](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/) sur la cryptographie. Le constat tient en une phrase : des découvertes mathématiques faites par des laboratoires d’intelligence artificielle fragilisent certains systèmes à clé publique, ceux qui permettent d’ouvrir une connexion sécurisée ou de signer un logiciel. L’alerte ne vient donc pas de l’ordinateur quantique, attendu depuis des années, mais de l’IA.

La note classe les urgences. Trois familles anciennes ou spécialisées sont à neutraliser immédiatement. Les courbes elliptiques de 256 bits, dont P-256 et Ed25519, sont à remplacer rapidement. Elles sont partout. La destination est la cryptographie dite post-quantique. Selon [**une synthèse du nouveau calendrier du NIST**](https://forethreat.com/news/us-post-quantum-cryptography-follow-up-nist-accelerated-transition-dec-2026/), P-256 et Ed25519 ne seraient plus admis après fin 2027, sauf exceptions.

Il manque pourtant l’essentiel : la preuve. OpenAI et Anthropic [**disent avoir trouvé ces faiblesses séparément**](https://www.bleepingcomputer.com/news/security/anthropic-openai-confirm-flaws-in-cryptography-securing-the-internet/), mais leur ampleur n’est pas publique et [**des cryptographes dénoncent ce secret**](https://www.axios.com/2026/12/14/cryptographers-open-letter-openai-anthropic). Nous devons donc décider sans pouvoir vérifier.

Le même jour, à Paris, le Premier ministre décrivait [**une vague de cyberattaques « sans précédent »**](https://www.france24.com/fr/france/20261230-cyberattaque-les-sites-de-l-assembl%C3%A9e-nationale-et-des-%C3%A9lections-l%C3%A9gislatives-pirat%C3%A9s), après le piratage du site de l’Assemblée nationale. Il attribue à l’IA le passage à une échelle industrielle et [**annonce que la sécurisation de l’existant passera avant les nouveaux usages numériques**](https://www.francemag.fr/article/4618/vague-cyberattaques-sebastien-lecornu-accelerer-securisation-systemes-etat), quitte à fermer temporairement des services publics. Les deux alertes ne parlent pas du même problème. L’une vise les mathématiques, l’autre des systèmes mal protégés. Elles disent pourtant la même chose : nous avons connecté plus vite que nous n’avons sécurisé.

## Une dépendance à inventorier, et à choisir

La première conséquence est un inventaire. Chaque organisation doit savoir où elle utilise ces algorithmes, puis traiter d’abord ce qui est critique, exposé sur Internet ou confidentiel pour longtemps. Beaucoup risquent de découvrir qu’elles l’ignorent.

La seconde est politique. Les faiblesses sont découvertes dans des laboratoires américains, évaluées par des agences américaines, et le remède est normalisé par une agence américaine. L’Europe n’est pas absente : l’ANSSI [**recommande depuis le 18 décembre**](https://cyber.gouv.fr/actualites/courbes-elliptiques-et-transition-post-quantique/) d’accélérer la transition et, par précaution, de passer à des courbes d’au moins 384 bits. Mais elle réagit à une information qu’elle n’a pas produite.

C’est exactement la question que je posais dans [**Pour un Stack Véhicule Européen**]({{ site.baseurl }}/2025/09/pour-un-stack-vehicule-europeen/) : réduire ses dépendances, puis choisir celles qui restent. J’y parlais de matériaux, d’énergie et de logiciel. Il faut y ajouter les mathématiques sur lesquelles s'appuient certains logiciels.

## La voiture obéit à qui sait signer

Une voiture moderne accepte un ordre parce qu’il porte la bonne signature. C’est vrai d’une mise à jour à distance, d’un message envoyé par un autre véhicule, d’une borne qui reconnaît le contrat de recharge. Si la signature devient falsifiable, le risque principal n’est plus l’espionnage mais l’usurpation : [**un logiciel piégé passerait pour celui du constructeur**](https://brandefense.io/pqc/industries/automotive/), potentiellement sur toute une flotte. 

L’automobile cumule deux handicaps. Le premier est le temps : une voiture vendue aujourd’hui roulera encore dans quinze ou vingt ans, peut-être bien après la date de péremption de sa cryptographie. Le second est l’inertie des standards. En Europe, les messages entre véhicules [**n’admettent que trois courbes**](https://brandefense.io/pqc/industries/automotive/), dont deux de 256 bits. Certaines clés sont par ailleurs inscrites dans les composants physiques et ne se remplacent pas à distance.

Cette couche de confiance s’ajoute à celles que je décrivais début décembre dans [**Le logiciel chinois monte dans la voiture, par en dessous**]({{ site.baseurl }}/2026/12/le-logiciel-chinois-monte-dans-la-voiture-par-en-dessous/) : où le logiciel embarqué est-il développé, qui le maintient et quels accès à distance permet-il ? Ajoutons une question : qui détient les clés, et peut-on en changer ?

## Déléguer la conduite, c’est déléguer la confiance

Tant qu’un humain conduit, il reste un dernier recours. Il peut freiner, douter, s’arrêter. À mesure que la conduite est déléguée, ce recours s’efface. Au niveau 2, le conducteur surveille et demeure responsable. Aux niveaux 3 et 4, [**le droit français transfère la responsabilité pénale au constructeur**](https://www.dbf-autos.fr/voiture-autonome-europe/) quand le système est actif dans ses conditions d’emploi. Sans conducteur, il ne reste que le logiciel et ceux qui peuvent le modifier.

Le cadre mondial adopté à l’ONU en juin 2026 rend ce point très concret. Il demande au constructeur un dossier de sécurité, un suivi en service et des mesures de cybersécurité, et [**il suppose que le véhicule n’apprend pas seul en roulant**](https://www.lexology.com/library/detail.aspx?g=abab235b-6296-4452-9646-6069684c731e). Mais cela signifie que le robot change de comportement par des mises à jour, donc par des fichiers signés. La signature devient une sorte de permis de conduire : qui la contrefait prend le volant, sans être dans la voiture.

En 2017, dans un [**petit précis à l’usage des décideurs**]({{ site.baseurl }}/2017/06/vehicules-autonomes-decideurs/), je proposais de voir que c’est le conducteur, et non la voiture, que l’on robotise. Il faut ajouter aujourd’hui que ce conducteur est le même dans des milliers de véhicules. Un humain se trompe seul. Une flotte peut se tromper, ou être trompée, d’un seul coup.

Cela ne condamne pas la conduite automatisée, qui pourrait éviter des accidents et rendre service à ceux qui ne conduisent pas. Cela fixe deux exigences : savoir s’arrêter en sécurité sans réseau, et pouvoir changer de cryptographie pendant toute la vie du véhicule.

## Et l’Europe ?

Le 9 décembre 2026, la Commission a présenté, dans son paquet DiversifyEU, [**une proposition de règlement sur les véhicules connectés et automatisés**](https://circabc.europa.eu/rest/download/d20ab4a2-3976-4957-85fe-58fdfb3de96d). Elle interdirait l’accès à distance depuis certains pays ou par des entités jugées à risque, et permettrait aux autorités de couper cet accès sans passer par le constructeur. Le Parlement et le Conseil doivent encore l’examiner, et les homologations ne seraient concernées qu’un an après son entrée en vigueur.

Le 15, deux votes ont suivi. Les États membres ont accepté d’étendre à l’Union [**l’homologation de la conduite assistée de Tesla**](https://www.dbf-autos.fr/voiture-autonome-europe/), qui reste de niveau 2. Le même jour, le Parlement a arrêté [**sa position sur l’omnibus automobile**](https://agenceurope.eu/fr/bulletin/article/14004/16/le-parlement-europeen-adopte-son-mandat-de-negociation-sur-lomnibus-automobile), avec une catégorie de petites voitures électriques produites en Europe, jusqu’à 4,2 mètres de long. En mars, l’Union avait déjà [**levé la limite des petites séries**](https://eur-lex.europa.eu/eli/reg_impl/2026/481/oj/eng) pour un premier usage sans conducteur, le stationnement automatisé.

Mis bout à bout, ces textes ouvrent la route à davantage d’automatisation tout en cherchant à contrôler qui peut y accéder. La proposition du 9 décembre regarde qui entre, pas vraiment la solidité de la serrure : ses articles ne traitent ni des signatures ni de la cryptographie. Celle-ci relève surtout de la gestion des risques imposée par le règlement ONU R155, qui [**ne cite pas le post-quantique**](https://brandefense.io/pqc/industries/automotive/).

Or une norme bien placée peut tout changer. Je le rappelais dans [**Une brève histoire des 20 dernières années de l’automobile**]({{ site.baseurl }}/2025/11/une-breve-histoire-des-20-dernieres-annees-de-lautomobile-des-normes-environneme/) : l’impossible devient parfois la norme, mais une norme centrée sur un seul levier crée un angle mort. Exiger des clés et des algorithmes remplaçables à l’homologation comblerait celui-ci.

## NIS2 et la loi Résilience : après le véhicule, l’entreprise

L’homologation contrôle le véhicule. La directive NIS2, elle, s’adresse aux organisations. La France vient de la transposer, avec plus de deux ans de retard, dans [**la loi Résilience du 23 décembre 2026**](https://www.vie-publique.fr/loi/295752-loi-resilience-infrastructures-critiques-cybersecurite-23-decembre-2026) (celle mentionnée par le premier ministre le 30/12), qui transpose aussi la directive REC sur les entités critiques. Environ 15 000 entités sont concernées. Les transports y figurent parmi les secteurs hautement critiques, et [**la construction automobile**](https://advisera.com/fr/nis2/autres-secteurs-critiques/) parmi les autres secteurs critiques de la directive.

Concrètement, [**les dirigeants devront approuver et superviser la gestion du risque cyber**](https://www.hlc.com/fr/publications/loi-resilience-ce-que-la-transposition-de-nis2-change-pour-15-000-entites), et les incidents importants être signalés à l’ANSSI dès les premières 24 heures. Les amendes peuvent atteindre 7 millions d’euros ou 1,4 % du chiffre d’affaires mondial pour une entité « importante ». Les décrets manquent encore, le Premier ministre les veut en quelques semaines. C’est l’occasion d’y inscrire l’inventaire des algorithmes et leur remplacement.

Dans [**Pour un Stack Véhicule Européen**]({{ site.baseurl }}/2025/09/pour-un-stack-vehicule-europeen/), je demandais ce qui se passerait si des mises à jour à distance non maîtrisées immobilisaient des véhicules. La loi commence à répondre. [**Son texte**](https://www.senat.fr/leg/pjl26-267.pdf) permet de tenir compte de l’origine d’un produit quand son fabricant est contrôlé par un État extérieur à l’Union. L’étape suivante se joue à Bruxelles, avec la révision du Cybersecurity Act, qui permettrait d’écarter des fournisseurs à haut risque. Elle est encore en négociation, et [**le compromis de décembre renonce à désigner des pays**](https://agenceurope.eu/fr/bulletin/article/13996/5/cybersecurity-act-le-nouveau-texte-de-compromis-renonce-a-la-liste-de-pays-a-haut-risque-et-preconise-levaluation-des-fournisseurs-au-cas-par-cas) au profit d’un examen au cas par cas.

Dans [**Les 2 prochaines années**]({{ site.baseurl }}/2026/09/les-2-prochaines-annees/), en septembre, je décrivais déjà ces textes comme un triptyque : sécuriser le produit, l’entreprise, puis la chaîne d’approvisionnement. J’en soulignais aussi la limite. Sans alternatives européennes pour les logiciels et les composants critiques, appliquer ces outils en cas de choc reviendrait à infliger une pénurie à notre propre industrie.

L’Europe construit donc trois étages : le véhicule avec R155, l’entreprise avec NIS2, les fournisseurs avec le futur Cybersecurity Act. Chacun est utile. Mais tous gèrent une complexité que personne ne propose de réduire. En 2018, [**un billet de la Fabrique des Mobilités**]({{ site.baseurl }}/2018/05/iot-bzh-coeur-de-securite-automobile-lopen-source/) prévenait déjà : « tout véhicule connecté sera attaqué ». Il défendait l’open source comme réponse. J’ajouterais une question préalable : fallait-il le connecter ?

## Le véli ou la réduction à la source

En matière de déchets, nous connaissons la règle : le meilleur est celui que l’on ne produit pas. Elle vaut pour le risque numérique. Une fonction qui n’est pas connectée n’a pas de connexion à protéger. Elle n’aura pas à migrer en 2027, ni lors de l’alerte suivante.

Les véhicules intermédiaires, les vélis, permettent ce choix. Légers, simples, répondant à la plupart des besoins du quotidien, ils n’ont pas besoin de la pile logicielle d’une berline de deux tonnes. La direction et le freinage peuvent rester mécaniques. La recharge sur une prise ordinaire se passe de contrat numérique entre le véhicule et la borne. L’entretien peut se faire à l’atelier, par un réparateur qui comprend ce qu’il a sous les yeux. Et le conducteur reste là, parfois même en pédalant pour les vélis actifs.

Cet avantage n’est pas automatique. Un véli bardé de télématique, avec une batterie verrouillée par son fabricant, reproduirait en petit les défauts de la voiture. La loi ne l’exempte d’ailleurs pas : le règlement R155 [**s’appliquera aux nouveaux types de véhicules de catégorie L**](https://agnile.com/blog/two-wheeler-ev-cybersecurity-r155-l-category-2027) à partir du 11 décembre 2027, puis aux types existants le 11 juin 2029, hors L1e conçus pour pédaler. Pour de petits constructeurs, chaque fonction connectée évitée devrait aussi alléger le dossier à défendre.

NIS2 joue dans le même sens. Beaucoup de constructeurs de vélis devraient rester sous ses seuils, fixés pour ces secteurs à 50 salariés, ou à plus de 10 millions d’euros de chiffre d’affaires et de bilan. Mais leurs clients, collectivités, opérateurs de transport ou grandes flottes, y seront souvent soumis et leur demanderont des comptes. Un véhicule dont le logiciel est court, ouvert et documenté répondra plus facilement. C’est ce que montrent les contrôleurs et les gestions de batterie en open source évoqués dans [**La robustesse est la nouvelle vitesse**]({{ site.baseurl }}/2025/11/la-robustesse-est-la-nouvelle-vitesse/).

Quatre principes suffiraient à un cahier des charges commun. Les fonctions vitales marchent sans réseau et ne se pilotent pas à distance. Ce qui est connecté l’est pour un service identifié, et peut être débranché. Les algorithmes et les clés sont remplaçables. Enfin, les clés survivent au fabricant, confiées à un tiers, pour que le véhicule reste réparable.

Le véli ne remplacera pas tous les usages de la voiture, et il ne règle pas la question des flottes déjà en circulation. Mais il rappelle une évidence que je défendais dans [**Sobres en matière, robustes en puissance**]({{ site.baseurl }}/2026/11/sobres-en-matiere-robustes-en-puissance-l-industrie-qu-il-nous-faut/) : la sobriété n’est pas un renoncement, c’est une forme de puissance.
