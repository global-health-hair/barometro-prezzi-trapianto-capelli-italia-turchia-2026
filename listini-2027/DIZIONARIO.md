# Dizionario delle colonne

File `turchia.csv` e `italia.csv`, UTF-8, separatore virgola, una riga per listino.

| Colonna | Significato |
|---|---|
| clinica | nome usato dal sito |
| tipo_entita | `clinica`, oppure `intermediario` se dichiara di operare con ospedali o cliniche partner |
| tecnica | tecnica coperta dal prezzo |
| prezzo_2000, prezzo_3000, prezzo_4000 | prezzo in euro per quel numero di innesti; vuoto se la pagina non permette di saperlo |
| minimo, massimo | solo per gli intervalli, in euro |
| tipo_prezzo | `F` fisso per 3.000 innesti · `D` «a partire da», o numero di innesti non indicato · `R` intervallo |
| notti_hotel | notti comprese nel prezzo; `n.i.` = hotel compreso, notti non indicate; vuoto per l'Italia |
| citazione | frase letterale della pagina, al massimo 15 parole |
| nota | avvertenze, conversioni indicate dalla clinica, totali calcolati |
| url | pagina letta |
| letto_il | data e ora della lettura (ISO 8601) |
| sha256 | impronta digitale del codice della pagina salvata |

`escluse.csv`: siti letti e non inclusi, con il motivo. `risultati.json`: l'uscita di `calcola.py`.
