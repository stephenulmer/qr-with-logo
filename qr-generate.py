#!/usr/bin/env python3
"""Generate a QR code PNG from the text in a file, with a logo in the center."""

import argparse
from pathlib import Path

import qrcode
from PIL import Image, ImageOps


## Parse arguments
parser = argparse.ArgumentParser(description="Make a QR code with centered logo.")
parser.add_argument("payload", nargs="?", type=Path, default=Path("vcard.vcf"),
                    help="File with QR contents (default: %(default)s)")
parser.add_argument("--logo", type=Path, default=Path("logo.png"),
                    help="logo image file (default: %(default)s)")
args = parser.parse_args()

if not args.payload.is_file():
    parser.error(f"Payload file {args.payload} is missing.")
if not args.logo.is_file():
    parser.error(f"Logo file {args.logo} is missing.")


##
## Create QR code object
##
qr = qrcode.QRCode(
    error_correction=qrcode.constants.ERROR_CORRECT_M,
    box_size=8,   # pixels per module
    border=4)     # margin size in modules

qr.add_data(args.payload.read_bytes())
qr.make(fit=True) # auto-size output
qr.print_ascii()  # show the user we did something


##
## Below is all image mainpulation
##

## Turn the QR code object into an actual image
qr_img = qr.make_image(fill_color="black", back_color="white").convert("RGBA")


## Load and resize the logo image
## ERROR_CORRECT_M can be missing 15%; be safe with 12%
logo = Image.open(args.logo).convert("RGBA")
logo_w = int(qr_img.width * 0.12 + 0.5)
logo_h = max(1, int(logo.height * logo_w / logo.width + 0.5))
logo = logo.resize((logo_w, logo_h), Image.Resampling.BICUBIC)


## Keep the QR code from showing through a transparent logo
## Create an empty tile the size of the logo; composit the logo onto it
backing = Image.new("RGBA", logo.size, (255, 255, 255, 255))
backing.alpha_composite(logo)
logo = ImageOps.expand(backing, border=8, fill=(255, 255, 255, 255))


## Composit the logo in the center of the QR code
x = (qr_img.width - logo.width) // 2
y = (qr_img.height - logo.height) // 2
qr_img.alpha_composite(logo, (x, y))


## Write final image to file
out = qr_img.convert("L")  # 8bpp, greyscale
out.save(args.payload.with_suffix(".png"),
         format="PNG",
         compress_level=9,
         optimize=True)
