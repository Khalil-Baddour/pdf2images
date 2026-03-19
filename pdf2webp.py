#!/usr/bin/env python3

import os, glob, configparser
from pdf2image import convert_from_path


def pdf2webp(pdf_dir, export_dir, dpi, quality):
    '''
    Cette fonction permet de convertir des fichiers pdf en format image web (webp)
    Un fichier config.ini est associé à ce programme, contennat les chemins 
    vers les fichiers pdf et le chemin d'export'

    '''
    for pdf_file in glob.glob(pdf_dir + '*.pdf'):
        name       = os.path.basename(pdf_file).replace('.pdf', '')
        output_dir = os.path.join(export_dir, name)
        os.makedirs(output_dir, exist_ok=True)
    
        print(f"Conversion : {name}...")
        for i, page in enumerate(convert_from_path(pdf_file, dpi=dpi)):
            page.save(os.path.join(output_dir, f"page-{i+1}.webp"), "WEBP", quality=quality)
    
        print(f" [OK] {name} terminé\n")
    



if __name__ == "__main__":

    config = configparser.ConfigParser()
    config.read('config.ini')
    pdf_dir    = config['paths']['pdf_dir']
    export_dir = config['paths']['export_dir']
    dpi        = int(config['settings']['dpi'])
    quality    = int(config['settings']['quality'])

    print(f"PDF source  : {pdf_dir}")
    print(f"Export vers : {export_dir}")
    print(f"DPI: {dpi} | Qualité: {quality}\n")

    pdf2webp(pdf_dir, export_dir, dpi, quality)