<p align="center"><img src="images/logo.png" width="150" alt="Logo de Graviton"></p>

<h1 align="center">Graviton</h1>

<p align="center"><strong>Transformer un télescope manuel en station d'imagerie pilotée par ordinateur.</strong><br>
Pièces imprimées en 3D · cartes ESP32 · plans et code ouverts, gratuits pour un usage non commercial</p>

<p align="center">
  <a href="https://github.com/nktrois/graviton-hardware"><img alt="Matériel : CC BY-NC-SA 4.0" src="https://img.shields.io/badge/matériel-CC_BY--NC--SA_4.0-2E54DD"></a>
  <a href="https://github.com/nktrois/graviton-software"><img alt="Logiciel : PolyForm Noncommercial" src="https://img.shields.io/badge/logiciel-PolyForm_Noncommercial-2E54DD"></a>
  <img alt="État : préversion 0.9" src="https://img.shields.io/badge/état-préversion_0.9-E8A33D">
  <img alt="Testé au banc et de jour, suivi pas encore validé de nuit" src="https://img.shields.io/badge/testé-banc_%26_jour-1F9D55">
  <img alt="Prépublication en préparation" src="https://img.shields.io/badge/prépublication-en_préparation-8A8F98">
</p>

<p align="center">
  <a href="#ce-que-vous-pouvez-construire-aujourdhui">Le construire</a> ·
  <a href="#ce-qui-est-déjà-mesuré">Mesures</a> ·
  <a href="#ce-qui-marche-aujourdhui">Ce qui marche</a> ·
  <a href="#prépublication">Prépublication</a> ·
  <a href="README.md">English</a>
</p>

<p align="center"><img src="images/graviton-mount-boomerang.gif" width="520" alt="La monture EQ5 pilotée par Graviton"></p>
<p align="center"><em>Une Sky-Watcher EQ5 manuelle pilotée par Graviton (vitesse ×12, aller et retour).</em></p>

<p align="center"><img src="images/moon_mosaic.jpg" width="760" alt="La Lune, mosaïque faite avec le télescope Graviton"></p>
<p align="center"><em><strong>Première nuit : la Lune.</strong> Maksutov 150/1800 et ASI585MC, vidéos enregistrées avec Graviton pendant que la
Lune défilait dans le champ. Le télescope était pointé à la main et la mosaïque a été assemblée à part : cette image ne montre pas de suivi
automatique. Une bande étroite au bord inférieur vient de l'image en direct et est moins nette.</em></p>

Cette première nuit dehors a été très instructive : ce qui ralentit une vraie séance, ce que le logiciel doit montrer
pendant l'enregistrement, et ce qu'il faut optimiser d'abord dans le suivi et l'autofocus. Et il en est déjà sorti une
image de la Lune entière.

> [!IMPORTANT]
> **Testé au banc et de jour. Une seule nuit dehors pour l'instant, télescope pointé à la main : le suivi et l'autofocus
> ne sont pas encore validés sur le ciel.** La mécanique, les deux firmwares et l'autofocus
> fonctionnent sur le vrai télescope. Graviton continue de grandir, avec d'autres parties matérielles et
> logicielles en route ; ce qui marche déjà est partagé dès maintenant (CAO, fichiers prêts à imprimer, firmwares,
> logiciel) pour ceux qui veulent construire une monture motorisée. Pour l'instant, Graviton s'utilise **sous surveillance** : vous lancez chaque mouvement et restez à côté
> de la monture.

## Graviton, c'est quoi ?

Graviton, c'est la motorisation d'un **Maksutov 150/1800** Sky-Watcher sur une monture **EQ5** manuelle, conçue et
imprimée à la maison. Le prototype a trois parties, chacune utilisable seule :

<table>
<tr>
<td width="33%" valign="top">

### 🔭 Monture
Un NEMA 17 court entraîne **directement** chaque vis sans fin de l'EQ5, sans courroie ni réducteur. Deux
TMC2209 donnent `0,70″` par micropas. L'ESP32-C6 parle **LX200** : n'importe quel planétarium ou logiciel de
capture peut la piloter.

</td>
<td width="33%" valign="top">

### 🎯 Focuser
Un `28BYJ-48` entraîne la molette de mise au point du Maksutov, vissé à la place des vis du barillet, **sans
perçage**. Le firmware parle **Moonlite**, reconnu par NINA, ASCOM et INDI.

</td>
<td width="33%" valign="top">

### 💻 Logiciel
Une **application de bureau** qui pilote la monture, le focuser et la caméra : aperçu en direct, captures et
autofocus.

</td>
</tr>
</table>

| La station complète | Le focuser sur le Maksutov 150 |
| :---: | :---: |
| ![Maksutov 150 sur l'EQ5 motorisée](images/photo_setup_complet_droit.jpg) | ![Focuser Graviton](images/photo_focuser_profil.jpg) |

## L'application Graviton

<p align="center"><img src="images/graviton-software-demarrage.gif" width="640" alt="Animation de démarrage de l'application Graviton"></p>

| La platine du focuser sur le Maksutov | Le focuser (rendu CAO) |
| :---: | :---: |
| <img src="images/photo_focuser_face.jpg" width="420" alt="Platine du focuser Graviton sur le Maksutov 150"> | <img src="images/rendu_focuser.png" width="300" alt="Rendu CAO du focuser Graviton"> |
| **Boîtier de commande du focuser (CAO)** | **Animation de démarrage sur son écran** |
| <img src="images/focuser_boitier.jpg" width="420" alt="Boîtier de commande du focuser : encodeur, levier d'autofocus et écran OLED"> | <img src="images/focuser_oled_demarrage.gif" width="340" alt="Animation Graviton sur l'écran OLED 0,96 pouce du focuser"> |

Une seule fenêtre pour piloter la monture, le focuser et la caméra : aperçu en direct, captures et autofocus.
Installation : [graviton-software](https://github.com/nktrois/graviton-software).

**Plugins.** Un fichier Python déposé dans `Documents\Graviton\plugins` obtient son panneau sur la page
Plugins, avec accès à la cible, au profil, à la caméra, à la monture et au focuser. Deux sont livrés avec
Graviton, tous deux sans Internet : *Muon Planétaire* (taille de la planète en pixels aujourd'hui,
échantillonnage, Barlow et fenêtre de capture conseillées) et *Muon Ciel profond* (taille de l'objet face au
champ, mosaïque si besoin). Un plugin qui plante est arrêté sans emporter l'application. La façon d'en écrire
un est décrite en tête de
[`plugins.py`](https://github.com/nktrois/graviton-software/blob/main/graviton_planetaire/plugins.py).

<p align="center"><img src="images/interface_fr.png" width="900" alt="L'application de bureau Graviton"></p>
<p align="center"><em>L'application en mode simulation (caméra et Jupiter simulés), comme pour les tests automatiques.</em></p>

## Ce que vous pouvez construire aujourd'hui

Tout est dans deux dépôts. Réglages d'impression, montage et câblage sont décrits sur chaque page.

| Dépôt | Contenu | Licence |
| --- | --- | --- |
| [**graviton-hardware**](https://github.com/nktrois/graviton-hardware) | CAO (OpenSCAD), STL prêts à imprimer, firmwares ESP32-C6 de la monture (LX200) et du focuser (Moonlite), guides de montage | CC BY-NC-SA 4.0 (matériel), PolyForm Noncommercial (firmwares) |
| [**graviton-software**](https://github.com/nktrois/graviton-software) | Application de bureau (pilotage de la monture et du focuser, caméra, autofocus), simulateurs et tests automatiques | PolyForm Noncommercial |

**Le chemin, étape par étape :**

1. **Imprimer** les pièces de la monture en ASA (ou en PETG solide si l'imprimante n'est pas fermée, voir
   [le choix de la matière](https://github.com/nktrois/graviton-hardware/blob/main/hardware/monture/eq5/README.fr.md#choix-de-la-matière)),
   puis le [focuser](https://github.com/nktrois/graviton-hardware/blob/main/hardware/focuser/mak150/README.fr.md) et son [boîtier de commande](https://github.com/nktrois/graviton-hardware/blob/main/hardware/focuser/boitier/README.fr.md) en PETG.
2. **Monter** l'[axe DEC](https://github.com/nktrois/graviton-hardware/blob/main/hardware/monture/eq5/axe-dec/README.fr.md)
   et l'[axe AD](https://github.com/nktrois/graviton-hardware/blob/main/hardware/monture/eq5/axe-ad/README.fr.md)
   sur l'EQ5, puis câbler le [boîtier électronique](https://github.com/nktrois/graviton-hardware/blob/main/hardware/monture/eq5/README.fr.md).
3. **Flasher** le [firmware de la monture](https://github.com/nktrois/graviton-hardware/blob/main/firmware/monture/README.fr.md)
   et le [firmware du focuser](https://github.com/nktrois/graviton-hardware/blob/main/firmware/focuser/README.fr.md).
4. **Connecter** avec [Graviton](https://github.com/nktrois/graviton-software), ou avec votre logiciel habituel
   en LX200 et Moonlite.

Le kit monture revient à **environ 60 € de pièces**, filaments compris (estimation indicative tirée de la
nomenclature).

| Axe DEC | Axe AD | Bloc moteur |
| :---: | :---: | :---: |
| ![Axe DEC monté sur l'EQ5](images/photo_axe_dec.jpg) | ![Axe AD monté sur l'EQ5](images/photo_axe_ad.jpg) | ![Bloc moteur](images/photo_bloc_moteur.jpg) |
| **Transmission (rendu CAO)** | **Boîtier électronique** | **Embout d'axe imprimé** |
| ![Vue éclatée de la transmission](images/rendu_eclate.jpg) | ![Boîtier électronique](images/photo_boitier.jpg) | ![Embout d'axe imprimé sur l'EQ5](images/photo_embout.jpg) |

## ⚠️ À lire avant de motoriser votre monture

Un moteur ne sent pas quand quelque chose gêne. Sur une EQ5 équipée de Graviton, **les blocs moteurs peuvent
taper la monture**, et le moteur DEC peut toucher le moteur AD dans une zone du ciel. Un mouvement qui ne
s'arrête pas à temps peut arracher les câbles ou casser une pièce.

- **Relevez d'abord vos propres butées**, à petite vitesse, avec
  [`outils/releve_butees.py`](https://github.com/nktrois/graviton-software/blob/main/outils/releve_butees.py) :
  la monture ne bouge **que tant qu'une touche est tenue**, et s'arrête dès qu'on la relâche. Vos pattes, vos
  câbles et votre contrepoids ne donneront peut-être pas les mêmes limites que les miens.
- **Restez à côté de la monture, la main sur le bouton STOP**, pendant chaque GOTO. Le firmware n'a pas de
  butées : la monture ne s'arrête que si vous l'arrêtez.
- **Laissez du mou aux câbles** autour des deux axes, et vérifiez-les à chaque changement de montage.

<p align="center"><img src="images/eq5_travel_limits.png" width="760" alt="Carte des débattements de l'EQ5 : plage AD au pôle et zone où le moteur DEC touche le moteur AD"></p>
<p align="center"><em>Débattements relevés sur mon EQ5. En rouge : la zone où le moteur DEC touche le moteur AD, avec 5° de marge ; son bord bas n'est pas encore relevé.</em></p>

## Comment les morceaux s'assemblent

<p align="center"><img src="images/architecture-fr.png" width="900" alt="Architecture de Graviton : focuser motorisé, monture EQ5 et caméra reliés en USB à l'application de bureau Graviton"></p>
<p align="center"><em>Seulement ce qui a tourné sur le vrai télescope.</em></p>

## Ce qui est déjà mesuré

Tout ce qui suit a été mesuré sur le vrai matériel, au banc ou de jour. Aucun chiffre de suivi
ou d'autofocus ne vient encore du ciel de nuit.

| Essai | Résultat |
| --- | --- |
| Monture, vitesse maximale (banc laser, Maksutov monté) | aucune perte de pas jusqu'à 360× sidéral en AD, jusqu'à 192× en DEC |
| Monture, vitesse sidérale (chronométrage de la vis sans fin, 22 min de suivi) | période de vis 598,9 s pour 598,4 s attendues : vitesse juste à environ 0,1 % |
| Monture, erreur au retournement (banc laser) | AD 824 ± 13″, DEC 1004 ± 48″ |
| Autofocus (de jour) | deux essais arrêtés à 14 et 46 pas du meilleur foyer de référence, pour une courbe de 363 pas de large |
| Jeu du focuser (de jour) | 257 ± 20 pas, désormais absorbé par l'approche de l'autofocus |
| Débattements de la monture | AD de −80,8° à +65,0° au pôle ; une zone où les blocs moteurs touchent la monture, relevée à la main |

<p align="center"><img src="images/af_day_birds_at_focus.jpg" width="640" alt="Deux oiseaux dans les branches, au foyer trouvé par l'autofocus"></p>
<p align="center"><em>Première lumière, de jour : deux oiseaux dans un arbre, au foyer trouvé par l'autofocus de Graviton.</em></p>

<p align="center"><img src="images/af_day_focus_curve.jpg" width="640" alt="Courbe de mise au point de référence et résultats de l'autofocus"></p>

**Deuxième séance de jour.** Une courbe de mise au point bien nette sur une scène qui remplit
le champ, puis dix balayages alternés qui mesurent le jeu du focuser. L'autofocus arrive maintenant toujours du
même côté du foyer, donc ce jeu ne déplace plus le résultat.

<p align="center"><img src="images/af_focus_curve_v2.png" width="720" alt="Courbe de mise au point : meilleur foyer 25 468 ± 3 pas, largeur à mi-hauteur 271 pas"></p>

<p align="center"><img src="images/af_backlash.png" width="720" alt="Meilleur foyer atteint par en dessous et par au-dessus : jeu de 257 ± 20 pas"></p>
<p align="center"><em>Meilleur foyer trouvé par en dessous (bleu) et par au-dessus (orange). Les deux dérivent lentement pendant la séance ; l'écart entre eux, 257 ± 20 pas, est le jeu du focuser.</em></p>

## Ce qui marche aujourd'hui

- [x] Prise directe sur les deux axes de l'EQ5, montée et testée sur la monture
- [x] Firmware de la monture (LX200) et du focuser (Moonlite)
- [x] Application de bureau : monture, focuser, caméra et autofocus
- [x] Autofocus sur une vraie cible (de jour)
- [x] Jeu du focuser mesuré, débattements de la monture relevés

## Prépublication

Une prépublication qui décrit le matériel et le logiciel est en préparation. Le lien arXiv et l'archive Zenodo
apparaîtront ici.

> [!WARNING]
> L'EQ5 n'a pas de butées mécaniques et le firmware n'a pas de butées logicielles. Ne laissez
> jamais un GOTO ou une nuit automatique sans surveillance.

## Auteur

Hugo Lefer, chercheur indépendant. ORCID [0009-0005-0912-6739](https://orcid.org/0009-0005-0912-6739).
Questions et retours bienvenus sur chaque dépôt.
