#!/bin/bash
products=("pineapple-refresh" "glazing-milk" "peptide-glazing-fluid" "barrier-restore-cream" "barrier-butter" "glazing-mist" "peptide-eye-prep" "peptide-lip-treatment")

mkdir -p static/images

for slug in "${products[@]}"; do
    img_url=$(curl -sL "https://www.rhodeskin.com/products/$slug" | grep -o 'https://[^"]*cdn/shop/files/[^"]*\.\(png\|webp\|jpg\)' | head -n 1)
    if [ -n "$img_url" ]; then
        echo "Downloading $img_url to static/images/${slug//-/_}.png"
        curl -sL "$img_url" -o "static/images/${slug//-/_}.png"
    else
        echo "Could not find image for $slug"
    fi
done
