# Cryptographie RSA en Python

Implémentation from scratch de l'algorithme RSA en Python pur, sans bibliothèque cryptographique externe.

## Algorithme

1. Génération de deux grands nombres premiers p et q
2. Calcul du module n = p×q et de l'indicatrice d'Euler φ(n) = (p-1)(q-1)
3. Choix de l'exposant public e et calcul de la clé privée d = e⁻¹ mod φ(n)
4. Chiffrement : c = mᵉ mod n
5. Déchiffrement : m = cᵈ mod n

## Contenu

- `RSA/` — Implémentation complète (génération de clés, chiffrement, déchiffrement)
- `prime_factorization.ipynb` — Exploration de la factorisation de nombres premiers

## Stack technique

- Python (bibliothèque standard uniquement), Jupyter

## Installation

```bash
jupyter notebook
```
