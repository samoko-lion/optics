#!/bin/sh
# Public STScI archive data. Run from this script's directory.
set -eu
mkdir -p ../beta394
download() {
  target=$1
  base=${target##*/}
  visit=${base%%_*}
  if [ "${visit#jw02780}" != "$visit" ]; then program=jw02780; else program=jw01411; fi
  case "$base" in
    *_calints.fits) original=$base ;;
    *) original=${base%.fits}_calints.fits ;;
  esac
  if [ ! -s "$target" ]; then
    curl --fail --location --silent --show-error --max-time 600 \
      "https://stpubdata.s3.amazonaws.com/jwst/public/$program/$visit/$original" -o "$target.part"
    mv "$target.part" "$target"
  fi
}
for sums in SHA256SUMS SHA256SUMS-beta; do
  while read -r hash file; do download "$file"; done < "$sums"
  sha256sum -c "$sums"
done
