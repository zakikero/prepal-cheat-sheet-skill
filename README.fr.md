[![Prepal pour Codex. Extrait de la feuille de probabilités avec un arbre et une grille de résultats pour deux dés.](docs/prepal-fr.png)](examples/probability/probability.pdf)

<p align="center">
  <a href="README.md"><strong>English</strong></a> &nbsp; · &nbsp;
  <a href="#installation-et-premier-essai">Installation</a> &nbsp; · &nbsp;
  <a href="examples/probability/probability.pdf">Voir le PDF</a> &nbsp; · &nbsp;
  <a href="https://github.com/zakikero/prepal-cheat-sheet-skill/raw/refs/heads/main/examples/probability/probability.docx">Télécharger le Word</a>
</p>

**Prepal** est un skill pour Codex qui transforme tes notes, tes diapos et tes anciens examens en une feuille de notes Word modifiable et un PDF prêt à imprimer. Donne-lui ta limite de pages et les documents que tu as sous la main. Un bilan séparé indique quels exercices tu peux résoudre avec la feuille et ce qui manque encore.

## Une page, six questions

Une machine choisit la boîte A dans 30 % des cas, sinon la boîte B. Les jetons rouges représentent 80 % du contenu de A et 20 % de celui de B. **Tu tires un jeton rouge. Quelle est la probabilité qu’il provienne de A ?**

Le barème accorde un point pour avoir tenu compte des *deux* façons de tirer un jeton rouge. Dans la première colonne, un arbre et un tableau montrent que sur 100 tirages, on s’attend à obtenir 24 jetons rouges de A et 14 de B. La réponse est donc **24 sur 38, soit environ 63 %**. La feuille explique aussi pourquoi diviser par 30 répondrait à une autre question.

| Démonstration en anglais | Ce que tu peux vérifier |
| --- | --- |
| [Notes de cours et exercices](examples/probability/brief.md) | Cinq thèmes, un barème sur trois points et une limite d’une page. |
| [PDF à imprimer](examples/probability/probability.pdf) · [Document Word](https://github.com/zakikero/prepal-cheat-sheet-skill/raw/refs/heads/main/examples/probability/probability.docx) | Quatre colonnes, des équations Word modifiables, dix tableaux et trois schémas. |
| [Bilan et vérification des réponses](examples/probability/review.md) | Essaie les questions 5 et 6, puis vérifie où trouver la méthode sur la feuille. |

<details>
<summary><strong>Afficher la feuille entière ici</strong></summary>

[![Feuille de probabilités en quatre colonnes sur les probabilités conditionnelles, les événements, le tirage, les lois discrètes et l’espérance.](examples/probability/preview.png)](examples/probability/probability.pdf)

</details>

Le cours est fictif et a été créé pour ce dépôt. Tu peux donc essayer Prepal sans partager tes notes personnelles.

## Installation et premier essai

**1. Installe le skill.** Copie cette demande dans Codex.

```text
Utilise $skill-installer pour installer ce skill. Conserve mes préférences actuelles.
https://github.com/zakikero/prepal-cheat-sheet-skill/tree/main/skills/prepal
```

**2. Crée ta feuille.** Joins [le cours de démonstration](examples/probability/brief.md) ou tes propres notes, ou indique le dossier du cours. Essaie cette demande dans un nouveau message.

```text
$prepal Prépare une feuille de notes en français sur une page de quatre colonnes.
Ajoute des exemples résolus et des schémas. Vérifie la feuille à l’aide des
exercices fournis. Remets-moi le Word, le PDF à imprimer et un bilan séparé.
```

## Comment Prepal choisit la matière

- **Un seul document suffit pour commencer.** Tu peux même coller quelques notes. Prepal t’indique quels fichiers supplémentaires seraient utiles et continue avec ce que tu as.
- **Les consignes de l’examen priment.** Prepal cherche les exercices, anciens examens, corrigés et barèmes dans les dossiers que tu partages. Il donne plus de place aux tâches fréquentes et aux étapes qui valent des points. Les notions obligatoires restent sur la feuille même si aucun exercice ne les aborde.
- **La feuille passe à l’épreuve des exercices.** Quand il y a assez de questions, Prepal en réserve quelques-unes pour tester la feuille. Il corrige les lacunes et refait les exercices concernés. Avec seulement des notes, il vérifie la feuille à partir de celles-ci et précise les limites de la révision.
- **Chaque colonne compte.** Si le contenu s’arrête avant 95 % de la hauteur utile, Prepal réexamine la colonne. Il récupère les espaces perdus pour ajouter des précisions utiles, conserve la taille des caractères et laisse de la place libre si la matière est épuisée.

## Personnaliser la feuille

[Par défaut](skills/prepal/assets/default-preferences.json), Prepal utilise le français canadien, deux pages imprimées au format Lettre, quatre colonnes par page et la police Calibri de 6,5 points. Tu peux changer la langue, la longueur, la police et les priorités. Prepal te demande si tu veux des exemples résolus et des schémas, sauf si tu l’as déjà précisé. Il mémorise tes choix seulement si tu le demandes.

```text
$prepal Cette fois, utilise trois colonnes et une police de 8 points.
Insiste sur le choix de la bonne formule. Ajoute des schémas, sans exemples résolus.
```

Vérifie les consignes de ton examen avant d’y apporter la feuille. Fais un essai d’impression **à 100 %, une page par face** pour vérifier la lisibilité et les marges.

<details>
<summary><strong>Installation, mises à jour et ancien planificateur</strong></summary>

Installe uniquement [skills/prepal](skills/prepal). L’installateur utilise normalement `$CODEX_HOME/skills` ou `~/.codex/skills` et s’arrête si le dossier existe déjà. Si le skill n’apparaît pas au message suivant, redémarre Codex.

Si l’ancien planificateur occupe le dossier `prepal`, déplace-le dans `exam-prep` avant l’installation. Utilise `$exam-prep` pour planifier tes révisions et `$prepal` pour tes feuilles de notes. Sauvegarde tes modifications et tes préférences locales avant toute mise à jour, y compris celles de l’ancien paquet `artifact-template-prepal-cheat-sheet`. Garde une seule copie active de chaque skill.

Pour une installation manuelle, utilise les arguments suivants avec [Skill Installer](https://learn.chatgpt.com/docs/build-skills).

```text
--repo zakikero/prepal-cheat-sheet-skill --path skills/prepal --ref main --method git
```

</details>

<details>
<summary><strong>Rendu, polices et contrôle du PDF</strong></summary>

Utilise un environnement Codex qui peut créer des documents Word et les exporter en PDF. Le [modèle Word](skills/prepal/assets/reference.docx) contient du texte générique. Les polices Calibri, Cambria Math et Consolas permettent de reproduire la mise en page au plus près. Si une police change, refais le rendu. Si le rendu est impossible, Prepal indique que le document Word reste à vérifier.

Pour utiliser le [script de vérification](skills/prepal/scripts/check_columns.py), installe `pypdfium2` et `Pillow`, puis exécute la commande ci-dessous depuis `skills/prepal`. Ajoute `--preferences applied.json` si tu utilises une mise en page personnalisée.

```sh
python scripts/check_columns.py sheet.pdf
```

Le rapport mesure la fin des colonnes et les bandes vides. Vérifie aussi la lisibilité des pages, les éléments coupés et la présence de toute la matière requise.

</details>

[Instructions du skill](skills/prepal/SKILL.md) · [Contenu et mise en page](skills/prepal/references/layout-and-content.md) · [Révision critique](skills/prepal/references/layout-and-content.md#critical-review) · [Préférences](skills/prepal/references/preferences.md)
