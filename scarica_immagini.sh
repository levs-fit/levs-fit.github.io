#!/usr/bin/env bash
# Scarica le immagini dal vecchio sito WordPress dentro images/
# e aggiorna i link nei file del sito. Va eseguito UNA volta,
# prima di spegnere il vecchio sito. Richiede curl.
set -euo pipefail
cd "$(dirname "$0")"
OLD="https://levs-fit.ca.infn.it/wp-content/uploads"
mkdir -p images
urls=$(grep -rhoE "$OLD/[^\")[:space:]]+" --include='*.qmd' --include='*.yml' . | sort -u)
for u in $urls; do
  name=$(basename "$u")
  echo "Scarico $name"
  curl -fsSL "$u" -o "images/$name"
done
# Sostituisce i link assoluti con percorsi locali
# (.qmd: /images/... che Quarto risolve da solo; .yml: images/... relativo alla radice)
for f in $(grep -rlE "$OLD/" --include='*.qmd' .); do
  sed -i.bak -E "s#$OLD/[0-9]{4}/[0-9]{2}/#/images/#g" "$f" && rm "$f.bak"
done
for f in $(grep -rlE "$OLD/" --include='*.yml' .); do
  sed -i.bak -E "s#$OLD/[0-9]{4}/[0-9]{2}/#images/#g" "$f" && rm "$f.bak"
done
echo "Fatto: le immagini sono in images/ e i link sono aggiornati."
