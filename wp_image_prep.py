#!/usr/bin/env python3
"""SEO-rename images before WordPress upload and report oversized files."""
import os,re,sys,unicodedata,hashlib
def slug(name):
    stem=os.path.splitext(name)[0]
    ascii_stem=unicodedata.normalize('NFKD',stem).encode('ascii','ignore').decode().lower()
    s=re.sub(r'[^a-z0-9]+','-',ascii_stem).strip('-')
    # Names with no ASCII letters (e.g. Urdu) get a stable hash so they are never empty or duplicated.
    return s or 'image-'+hashlib.sha1(stem.encode('utf-8')).hexdigest()[:8]
def main(folder):
    for f in sorted(os.listdir(folder)):
        if f.lower().endswith(('.jpg','.jpeg','.png','.webp')):
            size=os.path.getsize(os.path.join(folder,f))//1024
            print(f"{f} -> {slug(f)}{os.path.splitext(f)[1].lower()} ({size} KB){' OVERSIZED' if size>500 else ''}")
if __name__=='__main__':
    sys.stdout.reconfigure(errors='replace')  # non-UTF-8 consoles must not crash on Unicode filenames
    main(sys.argv[1] if len(sys.argv)>1 else '.')
