# Create QR Code from a Text File with Logo

Simple scripts to generate a QR code from the text in a file,
and overlay a "logo" in the middle.

An example *vcard.vcf* and *logo.png* are provided, so an example
QR code can be generated to test dependencies.


## Prerequisites

### python implementation

    python3 -m pip install "qrcode[pil]" pillow

### bash implementation (disused)

- qrtool
- ImageMagick (I'm using v7)

