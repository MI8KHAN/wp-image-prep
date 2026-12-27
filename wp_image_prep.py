#!/usr/bin/env python3
"""SEO-rename images before WordPress upload and report oversized files."""
import hashlib
import os,re,sys
def slug(name):
    stem = os.path.splitext(name)[0].lower()
    words = re.sub(r'[^a-z0-9]+', '-', stem).strip('-')
    return words or 'image-' + hashlib.sha256(stem.encode()).hexdigest()[:12]
def main(folder):
    for f in sorted(os.listdir(folder)):
        if f.lower().endswith(('.jpg','.jpeg','.png','.webp')):
            size=os.path.getsize(os.path.join(folder,f))//1024
            print(f"{f} -> {slug(f)}{os.path.splitext(f)[1].lower()} ({size} KB){' OVERSIZED' if size>500 else ''}")
if __name__=='__main__': main(sys.argv[1] if len(sys.argv)>1 else '.')
