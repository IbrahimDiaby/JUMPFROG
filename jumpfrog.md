# JUMPFROG GAME

La grenouille doit en exactement 2 sauts atteindre la planche 9.
Les planches ne faisant pas perdre la partie : 2, 3, 4, 6 et 9.
Soient les planches perdantes : 1, 5, 7 et 8.

Nous avons 2 dé : 
- Le dé 1 donne le premier saut.
- Le dé 2 donne le second saut.

Nous avons 5 parties suivantes : 
L1 : dé1 ==> 2 et dé2 ==> 6
L2 : dé1 ==> 4 et dé2 ==> 5
L3 : dé1 ==> 3 et dé2 ==> 5
L4 : dé1 ==> 5 et dé2 ==> 4
L5 : dé1 ==> 4 et dé2 ==> 6

2 - Déterminons les parties gagnantes 
* L1 n'est pas gagnante car le pont n'a pas de planche à l'emplacement 8 par conséquent la grenouille tombe (car la somme n'est pas égale à 9).
* L2 est gagnante car il atteint en exactement 2 sauts la planche 9 (L'emplacement 4 qui a une planche et 5 qui aboutie à la planche 9).
* L3 n'est pas gagnante car le pont n'a pas de planche à l'emplacement 8 par conséquent la grenouille tombe au second saut.
* L4 n'est pas gagnante car le pont n'a pas de planche à l'emplacement 5 par conséquent la grenouille tombe dès le premier saut.
* L5 n'est pas gagnante car le pont n'a pas de planche à l'emplacement 10 par conséquent la grenouille tombe (Il est important de noter que maximum que nous devons atteindre est 9 or 10 > 9 voir l'énoncé).

3 - Les valeurs du dé 1 donnant systématiquement une partie perdante sont:
1 et 5

4 - Les parties gagnantes autres que celles de la questions 2

dé1 ==> 3 et dé2 ==> 6

5 - Toutes les possibilités de traversées gagnantes:

dé1 ==> 3 et dé2 ==> 6
dé1 ==> 4 et dé2 ==> 5
dé1 ==> 6 et dé2 ==> 3

6 - Le pourcentage de réussir une traversée gagnante 

36 --> 100%
3 --> X%

=========

(3*100) / 36
100 / 12
25 / 3

=========

Nous avons (25/3)% soit 8.33% de chance d'avoir une traversée gagnante.


Programmation 
(Voir le code python à traduire en XCAS) 

Possibilité d'utiliser CHATGPT pour la transpilation.


