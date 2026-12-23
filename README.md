# Timelapse watcher (impressora 3D)

Script em Python que observa a pasta de timelapses brutos de uma
impressora 3D, converte cada video novo para 1080p com FFmpeg e
guarda o estado em JSON para nunca reprocessar o mesmo arquivo.

## Tecnologias
Python, FFmpeg, systemd timer (execucao periodica), estado idempotente.

## Como rodar
```bash
mkdir -p brutos processados
python watcher.py
```
Agende com cron ou systemd timer a cada poucos minutos; arquivos ja
processados sao pulados pelo arquivo de estado.
