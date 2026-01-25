# Dashboard analytique — Marché européen du miel africain (2005-2024)

Ce dossier contient les éléments visuels et analytiques pour une analyse complète du marché européen du miel africain, à intégrer dans le rapport ou une présentation professionnelle.

## 1. Graphique principal : Évolution des importations de miel africain par l’UE (2005-2024)
- Fichier : evolution_importations_miel_ue.png
- Description : Courbe illustrant la tendance générale, les pics et les creux sur 20 ans.

## 2. Graphique complémentaire : Part de marché par pays exportateur (2023-2024)
- Fichier : part_pays_exportateurs.png
- Description : Diagramme circulaire (camembert) montrant la répartition des principaux pays africains exportateurs de miel vers l’UE pour les deux dernières années.

## 3. Tableau de synthèse (déjà intégré dans le rapport)
- Année par année, importations totales et par pays.

## 4. Analyse rédigée
- Points clés sur la tendance, les cycles, les opportunités et les risques.

---

## Code Python pour générer le graphique complémentaire

```python
import matplotlib.pyplot as plt
labels = ['Tanzanie', 'Zambie', 'Madagascar', 'Éthiopie', 'Côte d’Ivoire']
values_2023 = [834, 645, 157, 271, 0]
values_2024 = [589, 353, 29, 51, 0]
fig, axs = plt.subplots(1, 2, figsize=(12,6))
axs[0].pie(values_2023, labels=labels, autopct='%1.1f%%', startangle=140)
axs[0].set_title('Part de marché 2023')
axs[1].pie(values_2024, labels=labels, autopct='%1.1f%%', startangle=140)
axs[1].set_title('Part de marché 2024')
plt.suptitle('Répartition des exportations africaines de miel vers l’UE')
plt.tight_layout()
plt.savefig('rapport_miel_ue/part_pays_exportateurs.png', dpi=300)
plt.show()
```

---

**À intégrer dans le rapport ou la présentation :**
- Graphique d’évolution (déjà généré)
- Diagramme circulaire de la part de marché par pays
- Tableaux de synthèse
- Analyse rédigée et recommandations

---

*Pour toute demande de visuel supplémentaire (histogramme, heatmap, etc.), précise le type d’analyse souhaitée !*
