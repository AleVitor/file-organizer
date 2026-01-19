from pathlib import Path

pastaDownloads = Path("Desktop/Downloads")
extensão_para_categoria = {
    ".txt": "Texto",
    ".pdf": "Pdf",
    ".docx": "Texto",
    ".csv": "Planilha",
    ".xlsx": "Planilha",
    ".xls": "Planilha",
    ".jpeg": "Imagem",
    ".png": "Imagem",
    ".gif": "Imagem",
    ".mp3": "Audio",
    ".wav": "Audio",
    ".aac": "Audio",
    ".mp4": "Video",
    ".mov": "Video",
    ".avi": "Video",
    ".mkv": "Video"
}

def categoriaDeArquivo(arquivo):
    sufixo = arquivo.suffix.lower()
    categoria = extensão_para_categoria.get(sufixo)
    if categoria is None:
        return 'Outros'
    else:
        return categoria
    

def verificarECriarPasta(arquivo, pastaRaiz):
    nomePasta = categoriaDeArquivo(arquivo)
    destino_dir = pastaRaiz / nomePasta
    destino_dir.mkdir(parents=True, exist_ok=True)

for arquivo in pastaDownloads.iterdir():
    if not arquivo.is_file():
        continue

    if arquivo.name.startswith("."):
        continue

    verificarECriarPasta(arquivo, pastaDownloads)
    pasta = categoriaDeArquivo(arquivo)
    destino = (f'Desktop/Downloads/{pasta}/{arquivo.name}')
    arquivo.rename(destino)