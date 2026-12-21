# wp-image-prep
SEO-rename images before WordPress upload and flag oversized files (>500 KB). Python, no dependencies.
`python3 wp_image_prep.py ./images`

Set a different size limit with `python3 wp_image_prep.py ./images --max-kb 250`.
The default is 500 KB. The report displays whole KB, but checks the exact byte
count (1 KB = 1024 bytes). A file exactly at the limit is not marked `OVERSIZED`.

Keywords: WordPress image SEO, rename images for SEO, bulk image rename, WebP preparation. MIT.
