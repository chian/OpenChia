#!/usr/bin/env bash
# Download and prepare, with the benchmark's own code (prepare.py), every competition Kaggle lets this account
# download (runs/hpc/plan/mle_reachable.txt), smallest first. One that is already prepared is left as it is.
. "$(dirname "${BASH_SOURCE[0]}")/places.sh"
mkdir -p "$KEEP/prepare_logs"
for id in spooky-author-identification random-acts-of-pizza nomad2018-predict-transparent-conductors text-normalization-challenge-english-language text-normalization-challenge-russian-language aerial-cactus-identification leaf-classification denoising-dirty-documents jigsaw-toxic-comment-classification-challenge tabular-playground-series-may-2022 mlsp-2013-birds tabular-playground-series-dec-2021 dog-breed-identification plant-pathology-2020-fgvc7 dogs-vs-cats-redux-kernels-edition new-york-city-taxi-fare-prediction histopathologic-cancer-detection aptos2019-blindness-detection ranzcr-clip-catheter-line-classification smartphone-decimeter-2022 h-and-m-personalized-fashion-recommendations siim-isic-melanoma-classification; do
  if [ -s "$KEEP/data/$id/prepared/public/description.md" ]; then echo "$(date +%H:%M) $id already prepared"; continue; fi
  "$B/.venv/bin/python" "$SUITE/prepare.py" $id "$KEEP/data" > "$KEEP/prepare_logs/$id.log" 2>&1
  echo "$(date +%H:%M) $id exit $? | $(du -sh "$KEEP/data/$id" 2>/dev/null | cut -f1) | $(tail -1 "$KEEP/prepare_logs/$id.log" | cut -c1-160)"
done
echo "ALL DONE"
