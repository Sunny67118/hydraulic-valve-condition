# hydraulic-valve-condition

Projet personnel sur données publiques : prédire l'état d'une vanne hydraulique à partir des capteurs d'un banc d'essai.

Données : « Condition monitoring of hydraulic systems » (UCI Machine Learning Repository), 2205 cycles de 60 s, 17 capteurs.

## Découpage des données

**Pourquoi ne pas mélanger les cycles au hasard.** L'état de la vanne a été réglé par paliers d'environ 10 cycles consécutifs, et deux cycles voisins sont presque identiques. Si on mélangeait les cycles au hasard, des quasi-jumeaux se retrouveraient à la fois en entraînement et en test. Le modèle paraîtrait excellent sans avoir appris à diagnostiquer la vanne : c'est une fuite de données.

**Règle retenue.**
- Les cycles sont regroupés en blocs de 30 cycles consécutifs (`bloc = numéro_de_cycle // 30`).
- Test final : 1 bloc sur 5 (`bloc % 5 == 4`), soit 420 cycles. Il est mis de côté et n'est utilisé qu'une seule fois, à la fin.
- Développement : les 1785 cycles restants. Les modèles y sont comparés par validation croisée par blocs (`GroupKFold`, 5 plis), sans jamais couper un bloc en deux.

**Contrôle.** Les 4 états de vanne (73, 80, 90 et 100 %) sont présents dans le test final et dans chacun des 5 plis.

**Limites.**
- Les cycles situés aux frontières entre blocs restent voisins de cycles de l'autre côté : un peu de fuite subsiste.
- Le test contient 60 % de vannes à 100 %, contre 51 % dans l'ensemble, parce que certains blocs de test tombent dans les longues séries de cycles sains. On juge donc les modèles au F1 macro plutôt qu'à l'accuracy.

**Référence à battre.** Un modèle qui répond toujours « 100 % » obtient, en validation croisée par blocs, une accuracy de 48,9 %, une accuracy équilibrée de 25 % et un F1 macro de 0,16.
