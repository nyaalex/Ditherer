# Ditherer

This is a very basic script to dither and downscale images to GIFs. I made this
because I wanted retro images on my website, but was unsatisfied with the
existing available tools. Most ditherers will either output JPG, which doesn't
even handle indexed colour, or PNG files in 24-bit colour.

Alternatively, when using GIF converters they either make it an animation, use
quantization, don't let you pick the dithering, or can't handle transparency.
My script shoves everything into the web-safe palette with ordered dithering 
and handles transparency, as well as downscaling it for extra crunchyness.

## Installation

I recommend `pipx`

```sh
pipx install git+https://github.com/nyaalex/Ditherer
```

## Usage

```sh
dither input.jpeg out.gif [--size 256]
```
