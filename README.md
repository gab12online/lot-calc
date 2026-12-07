# lot-calc

🇬🇧 Small CLI that computes the **position size (lots)** from your account balance, risk per trade and stop-loss distance. Educational tool, built with gold (XAUUSD) in mind.
🇫🇷 Petit outil en ligne de commande qui calcule la **taille de position (lots)** à partir du solde, du risque par trade et de la distance du stop-loss. Outil pédagogique, pensé pour l'or (XAUUSD).

## Usage / Utilisation

```bash
python3 lot_calc.py --balance 10000 --risk 1 --entry 2400 --stop 2395
```

```
risk amount : 100.00
stop dist.  : 5
lots        : 0.20
loss @ stop : 100.00
```

Options: `--contract-size` (default 100 units per lot), `--lot-step` (default 0.01), `--max-lot`.
Lots are always **rounded down**, so the loss at the stop never exceeds the risk you set.
Les lots sont toujours **arrondis vers le bas** : la perte au stop ne dépasse jamais le risque choisi.

## Tests

```bash
python3 -m unittest -v
```

## Limits / Limites

Assumes the account currency equals the quote currency (e.g. USD) and ignores spread, slippage and commissions. Check your broker's contract specs.
Suppose que la devise du compte est la devise de cotation (ex. USD) et ignore spread, slippage et commissions. Vérifie les spécifications de ton courtier.

⚠️ Educational only — not financial advice. Trading involves risk. / Usage pédagogique uniquement — pas un conseil financier. Le trading comporte des risques.

## License

MIT
