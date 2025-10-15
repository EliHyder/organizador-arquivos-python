import pathlib


meus_downloads = pathlib.Path("Automatizador de Organização de Arquivos/Downloads")
meus_downloads.mkdir(exist_ok=True)
meus_doucumentos = pathlib.Path("Automatizador de Organização de Arquivos/Documentos")
meus_doucumentos.mkdir(exist_ok=True)
meus_imagens = pathlib.Path("Automatizador de Organização de Arquivos/Imagens")
meus_imagens.mkdir(exist_ok=True)

tipos_arquivos = {
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff"],
    }

(meus_downloads / "relatorio.pdf").touch()
(meus_downloads / "foto.jpg").touch()
(meus_downloads / "apresentacao.pptx").touch()

mapa_pastas = {
    "Documentos": meus_doucumentos,  # Correção: O nome da variável é 'meus_doucumentos'
    "Imagens": meus_imagens
}

for arquivo in meus_downloads.iterdir():
    if arquivo.is_file():
        extensao = arquivo.suffix.lower()
        for categoria, extensoes in tipos_arquivos.items():
            if extensao in extensoes:
                destino = mapa_pastas[categoria]
                arquivo.rename(destino / arquivo.name)
                break

