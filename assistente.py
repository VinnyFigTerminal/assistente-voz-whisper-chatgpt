"""Transcreve uma pergunta gravada e salva a resposta falada."""

import argparse
import os
from pathlib import Path
import sys

from gtts import gTTS, gTTSError
from gtts.lang import tts_langs
from openai import OpenAI, OpenAIError


def responder(cliente, audio, idioma, nome_idioma, destino, modelo):
    with audio.open("rb") as gravacao:
        resultado = cliente.audio.transcriptions.create(
            model="whisper-1",
            file=gravacao,
        )

    pergunta = resultado.text.strip()
    if not pergunta:
        raise ValueError("O áudio não produziu uma transcrição. Tente outra gravação.")

    resposta = cliente.responses.create(
        model=modelo,
        instructions=(
            f"Responda em {nome_idioma} ({idioma}), com linguagem natural para leitura "
            "em voz alta. Seja direto e evite formatação Markdown."
        ),
        input=pergunta,
        max_output_tokens=450,
        store=False,
    ).output_text.strip()
    if not resposta:
        raise ValueError("O modelo não retornou uma resposta em texto.")

    voz = gTTS(text=resposta, lang=idioma)
    with destino.open("xb") as arquivo:
        try:
            voz.write_to_fp(arquivo)
        except (gTTSError, OSError):
            arquivo.close()
            destino.unlink(missing_ok=True)
            raise

    return pergunta, resposta


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audio", type=Path, help="Caminho do arquivo de áudio")
    parser.add_argument("--idioma", default="pt", help="Idioma da resposta, como pt, en ou es")
    parser.add_argument("--saida", type=Path, default=Path("resposta.mp3"))
    args = parser.parse_args()

    if not args.audio.is_file():
        parser.error("Informe um arquivo de áudio existente.")
    if args.saida.suffix.lower() != ".mp3":
        parser.error("O caminho de saída deve terminar em .mp3.")
    if args.saida.exists() or not args.saida.parent.is_dir():
        parser.error("Use um caminho novo em um diretório existente para a saída.")
    idiomas = tts_langs()
    if args.idioma not in idiomas:
        parser.error(f"Idioma de resposta indisponível no gTTS: {args.idioma}")
    if not os.getenv("OPENAI_API_KEY"):
        parser.error("Configure a variável de ambiente OPENAI_API_KEY.")

    try:
        with OpenAI(timeout=60.0, max_retries=1) as cliente:
            pergunta, resposta = responder(
                cliente,
                args.audio,
                args.idioma,
                idiomas[args.idioma],
                args.saida,
                os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
            )
    except (OpenAIError, gTTSError, OSError, ValueError) as erro:
        print(f"Falha ao gerar a resposta: {erro}", file=sys.stderr)
        return 1

    print(f"Transcrição: {pergunta}")
    print(f"Resposta: {resposta}")
    print(f"Áudio salvo em {args.saida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
