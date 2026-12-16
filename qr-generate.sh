#!/bin/bash
##
## Generate a QR code from the payload in a text file.
##

LOGO="logo.png"

if [ -n "$1" ] ; then
  VCARD="$1"
else
  VCARD="vcard.vcf"
fi

if [ ! -e ${VCARD} ] ; then
  echo "VCARD file ${VCARD} is missing."
  exit 1
fi

qrtool encode \
  --variant normal \
  --error-correction-level m \
  --size 8 \
  --margin 4 \
  --read-from ${VCARD} | \
magick \
  \( png:- \
     -filter point \
     -set option:logow "%[fx:round(w*0.12)]" \
  \) \
  \( ${LOGO} \
     -filter mitchell \
     -resize "%[option:logow]x" \
     -bordercolor white \
     -border 8x8 \
  \) \
  -gravity center \
  -composite \
  -colorspace Gray \
  -strip \
  -define png:compression-level=9 \
  ${VCARD%.*}.png

