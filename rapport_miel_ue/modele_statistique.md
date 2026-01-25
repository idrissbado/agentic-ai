# Modélisation statistique de l’estimation de la capacité de production

## Variables observées
- $R_i$ : nombre total de ruches détenues par l’unité $i$
- $R^*_i$ : nombre de ruches productives de $i$
- $V_i$ : volume total de miel produit (litres)
- $A_i$ : volume autoconsommé
- $T_i$ : typologie de la coopérative ($T_i=1$ collective, $T_i=2$ achat)

## Production nette
\[
C_i = V_i - A_i
\]

## Estimateur robuste (stratifié, moyenne tronquée)
Population divisée en $H$ strates homogènes (ex : type de coopérative).

Pour chaque strate $h$ ($h=1,\ldots,H$) :
- $N_h$ : taille de la strate (population)
- $n_h$ : taille de l’échantillon
- $y_{hi}$ : production nette observée pour l’unité $i$ de la strate $h$

Moyenne tronquée dans chaque strate :
\[
\overline{y}_h^{(t)} = \text{moyenne des } y_{hi} \text{ après exclusion des valeurs extrêmes}
\]

Estimateur global :
\[
\widehat{C}_{\text{final}} = \sum_{h=1}^H N_h \cdot \overline{y}_h^{(t)}
\]

## Validation par bootstrap
- Répéter le calcul de $\widehat{C}_{\text{final}}$ sur des échantillons tirés aléatoirement (avec remise)
- En déduire un intervalle de confiance empirique

## Interprétation
Cette méthode garantit robustesse et fiabilité, même en présence de valeurs extrêmes ou d’hétérogénéité structurelle.
