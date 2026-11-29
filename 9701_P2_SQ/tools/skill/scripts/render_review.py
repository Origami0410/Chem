#!/usr/bin/env python3
"""Render every PDF page and small contact sheets for visual QA, not delivery."""
import argparse
from pathlib import Path
import fitz
from PIL import Image, ImageDraw

p=argparse.ArgumentParser(description=__doc__)
p.add_argument('pdf',type=Path)
p.add_argument('--output',type=Path,required=True)
p.add_argument('--dpi',type=int,default=110)
a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
with fitz.open(a.pdf) as doc:
    thumbnails=[]
    for i,page in enumerate(doc):
        path=a.output/f'page-{i+1:03}.png'
        page.get_pixmap(dpi=a.dpi,alpha=False).save(path)
        with Image.open(path) as im:
            im.thumbnail((280,390))
            tile=Image.new('RGB',(300,425),'#dbe4e7')
            tile.paste(im,((300-im.width)//2,10))
            ImageDraw.Draw(tile).text((10,405),f'Page {i+1}',fill='black')
            thumbnails.append(tile)
    for start in range(0,len(thumbnails),12):
        subset=thumbnails[start:start+12]
        sheet=Image.new('RGB',(1200,425*((len(subset)+3)//4)),'white')
        for n,tile in enumerate(subset):sheet.paste(tile,((n%4)*300,(n//4)*425))
        sheet.save(a.output/f'contact-{start//12+1:02}.png')
    print(f'{len(doc)} pages rendered to {a.output}')
