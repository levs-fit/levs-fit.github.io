# Sito LEvS-fit (Quarto)

Nuova versione del sito https://levs-fit.github.io/.

## Vederlo subito localmente

Apri `_site/index.html` con un browser.

## Lavorarci

1. Installa Quarto: https://quarto.org/docs/get-started/
2. Da terminale, nella cartella del progetto:
   ```
   quarto preview
   ```
   Si apre il sito nel browser e si aggiorna da solo a ogni salvataggio.

## Dove sta cosa

| Cosa vuoi cambiare | File |
|---|---|
| Menu, footer, titolo | `_quarto.yml` |
| Home (risultato in evidenza, ultime novità) | `index.qmd` |
| Risultati dei fit | `results/*.qmd` (una pagina per argomento) |
| Pubblicazioni | `papers.yml` |
| Talk | `talks.yml` |
| Membri | `members_data.yml` |
| Dottorandi | `phd_students.yml` |
| Data release | `data.qmd` |
| News | `news.qmd` |
| Colori e font | `styles.scss` |

**Ultimi paper in home:** la sezione "Recent papers" mostra da sola i primi 4 elementi di `papers.yml`.

**Aggiungere un paper:** copia un blocco in `papers.yml`, mettilo in cima e cambia i campi (`year`, `authors`, `title`, `journal`, `arxiv`, `doi`). I link ad arXiv, alla rivista e a INSPIRE vengono generati da soli.

**Aggiungere un risultato:** copia un blocco `:::: {.result}` in una pagina di `results/` e cambia riferimento, titolo, didascalia e immagine. Le formule si scrivono in LaTeX tra `$...$`.

## Immagini

Le immagini sono in `images/` e si richiamano con `/images/nome.png`.

## Pubblicare su GitHub Pages

1. Su GitHub: Settings → Pages → Source: **GitHub Actions**.
2. A ogni push su `main`, il workflow in `.github/workflows/publish.yml` ricostruisce e pubblica il sito.

## Correzioni rispetto al sito attuale

- Pagina NSI: il titolo del paper era quello di 2509.04205; ora è quello corretto di 2509.22178 ("When backgrounds become signals...").
- Didascalia dell'angolo di mescolamento: E158 è PRL 95, 081601 (2005), non 2025.
- Paper sul Migdal effect: era nell'elenco 2024 con anno 2023; ora PLB 852 (2024).
- Paper sui mediatori leggeri: nel titolo mancava (g − 2)μ, che sul vecchio sito non veniva visualizzato.
- Talk di M. Cadeddu al Magnificent CEvNS 2025: indicato come "Valencia (Rio 2025)", ora Rio de Janeiro.
- Refusi corretti ("ToWard ... detectos", "View moRe", "READM", "highight", "Vorrabbi").
- Il modulo di contatto, che chiedeva anche il numero di telefono, è sostituito dall'indirizzo della mailing list.

## Global fit (pagina Latest global fits)

I plot originali vanno in `images/global_src/`. Lo script `python3 scripts/watermark_global.py` aggiunge il logo semitrasparente e scrive le versioni finali in `images/`. Per un plot nuovo aggiungi una riga in `SPOTS` nello script con nome del file, posizione (x, y) e larghezza del logo in pixel. Ricorda di aggiornare la data in `results/global-fits.qmd` e in `results/index.qmd`.

## Il nome LEvS-fit

Nei file del sito il nome si scrive sempre **LEvS-fit**, con la *v* latina: è la grafia che i motori di ricerca indicizzano. Dopo ogni `quarto render`, lo script `scripts/nu_glyph.py` fa disegnare quella *v* come una ν corsiva nel colore del logo (stile `.nu` in `styles.scss`). Titoli delle pagine, BibTeX e testi alternativi delle immagini restano con la *v* latina.
