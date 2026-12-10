# Sito LEνS-fit (Quarto)

Nuova versione del sito https://levs-fit.ca.infn.it/, con tutti i contenuti del sito WordPress/Kubio migrati in file di testo.

## Vederlo subito

Apri `_site/index.html` con Firefox. Le immagini vengono ancora caricate dal vecchio sito, quindi serve una connessione.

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

Per ora le immagini puntano al vecchio sito. Prima di spegnerlo, esegui una volta:

```
./scarica_immagini.sh
```

Lo script le scarica in `images/` e aggiorna i link. Le immagini nuove vanno in `images/` e si richiamano con `/images/nome.png`.

## Pubblicare su GitHub Pages

1. Crea un repository (meglio in un'organizzazione GitHub del gruppo, non su un account personale) e carica questa cartella.
2. Su GitHub: Settings → Pages → Source: **GitHub Actions**.
3. A ogni push su `main`, il workflow in `.github/workflows/publish.yml` ricostruisce e pubblica il sito.
4. Per tenere l'indirizzo levs-fit.ca.infn.it: crea un file `CNAME` contenente `levs-fit.ca.infn.it`, inseriscilo anche in Settings → Pages → Custom domain, e chiedi al calcolo INFN un record DNS CNAME verso `<nome-organizzazione>.github.io`.

## Correzioni rispetto al sito attuale

- Pagina NSI: il titolo del paper era quello di 2509.04205; ora è quello corretto di 2509.22178 ("When backgrounds become signals...").
- Didascalia dell'angolo di mescolamento: E158 è PRL 95, 081601 (2005), non 2025.
- Paper sul Migdal effect: era nell'elenco 2024 con anno 2023; ora PLB 852 (2024).
- Paper sui mediatori leggeri: nel titolo mancava (g − 2)μ, che sul vecchio sito non veniva visualizzato.
- Talk di M. Cadeddu al Magnificent CEvNS 2025: indicato come "Valencia (Rio 2025)", ora Rio de Janeiro.
- Refusi corretti ("ToWard ... detectos", "View moRe", "READM", "highight", "Vorrabbi").
- Il modulo di contatto, che chiedeva anche il numero di telefono, è sostituito dall'indirizzo della mailing list.

## Da sistemare sul vecchio sito WordPress, intanto

- La pagina "Formalism" (`?page_id=129`) è il modello demo di Kubio ed è pubblica: contiene affiliazioni inventate ("Affiliation with CERN", "Member of APS", "Partnered with IEEE", "Certified by NIST"). Va eliminata o messa in bozza.
- Sono pubblicati quattro post di prova ("Ciao mondo!", "Hello World 1/2/3"): vanno cancellati.
- Nell'intestazione delle pagine interne compare "© 2019".

## Global fit (pagina Latest global fits)

I plot originali vanno in `images/global_src/`. Lo script `python3 scripts/watermark_global.py` aggiunge il logo semitrasparente e scrive le versioni finali in `images/`. Per un plot nuovo aggiungi una riga in `SPOTS` nello script con nome del file, posizione (x, y) e larghezza del logo in pixel. Ricorda di aggiornare la data in `results/global-fits.qmd` e in `results/index.qmd`.
