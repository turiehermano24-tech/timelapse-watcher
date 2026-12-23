"""Watcher de timelapse de impressora 3D.

Observa uma pasta de videos brutos; video novo e convertido com FFmpeg
(escala para 1080p) e registrado num arquivo de estado, para nunca
reprocessar o mesmo arquivo. Feito para rodar por systemd timer.
"""
import json, subprocess, sys
from pathlib import Path

BRUTOS = Path("brutos")
PROCESSADOS = Path("processados")
ESTADO = Path("estado.json")

def carregar_estado():
    return json.loads(ESTADO.read_text()) if ESTADO.exists() else {}

def processar(video: Path, destino: Path):
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(video),
         "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease,"
                "pad=1920:1080:(ow-iw)/2:(oh-ih)/2",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
         "-c:a", "aac", str(destino)],
        check=True, capture_output=True)

def main():
    PROCESSADOS.mkdir(exist_ok=True)
    estado = carregar_estado()
    for video in sorted(BRUTOS.glob("*.mp4")):
        chave = f"{video.name}:{video.stat().st_size}"
        if chave in estado:
            continue
        destino = PROCESSADOS / video.name
        try:
            processar(video, destino)
            estado[chave] = "ok"
            print(f"processado: {video.name}")
        except subprocess.CalledProcessError:
            estado[chave] = "erro"
            print(f"falhou: {video.name}", file=sys.stderr)
        ESTADO.write_text(json.dumps(estado, indent=2))

if __name__ == "__main__":
    main()
