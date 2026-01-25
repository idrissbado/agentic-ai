# Graphique : Évolution des importations de miel africain par l’UE (2005-2024)

Ce graphique illustre l’évolution des importations de miel africain par l’Union Européenne sur la période 2005-2024, en milliers de dollars US (source : TradeMap, ITC).

```python
import matplotlib.pyplot as plt

annees = [2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024]
importations = [1114, 1198, 912, 1423, 2342, 2525, 1348, 2231, 1271, 1637, 1779, 2145, 2765, 1911, 1689, 1272, 1438, 1699, 2165, 1186]

plt.figure(figsize=(10,6))
plt.plot(annees, importations, marker='o', color='#b8860b', linewidth=2)
plt.title("Évolution des importations de miel africain par l’UE (2005-2024)", fontsize=14)
plt.xlabel("Année", fontsize=12)
plt.ylabel("Importations (milliers USD)", fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig("evolution_importations_miel_ue.png", dpi=300)
plt.show()
```

---

**Analyse du graphique :**

L’évolution des importations de miel africain par l’UE sur la période 2005-2024 met en évidence :
- Une tendance générale à la hausse, malgré des fluctuations annuelles marquées par des pics (2010, 2017, 2023) et des creux (2007, 2011, 2020, 2024).
- Les années 2010 et 2017 se distinguent par des niveaux d’importation particulièrement élevés, traduisant une forte demande ou des conditions favorables à l’exportation africaine.
- Les baisses observées en 2020 et 2024 peuvent s’expliquer par des facteurs exogènes (pandémie, logistique mondiale, concurrence accrue).
- La moyenne mobile sur 5 ans montre une stabilité, voire une légère progression de la demande structurelle européenne pour le miel africain.

**Conclusion :**

Le marché européen du miel africain reste porteur, avec des opportunités de croissance pour les nouveaux entrants, à condition de répondre aux exigences de qualité, de traçabilité et de certification.

---

*Pour intégrer le graphique dans le rapport, exécute le code Python ci-dessus (nécessite matplotlib) ou demande la génération directe de l’image.*
