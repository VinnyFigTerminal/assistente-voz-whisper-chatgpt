# Assistente de voz com Whisper e ChatGPT

Projeto em Python inspirado no desafio da DIO. O aplicativo recebe uma pergunta gravada, transcreve o áudio com Whisper, gera uma resposta com um modelo da OpenAI e salva a fala em MP3 com gTTS. [Artigo do desafio](https://web.dio.me/articles/conversando-por-voz-com-o-chatgpt-utilizando-whisper-openai-e-python)

## Executar

Use Python 3.10 ou superior. Crie um ambiente virtual e instale as dependências.

```bash
python -m venv .venv
```

Ative o ambiente com `.venv\Scripts\Activate.ps1` no PowerShell ou `source .venv/bin/activate` no Bash e execute `python -m pip install -r requirements.txt`. Configure `OPENAI_API_KEY` no ambiente e execute:

```bash
python assistente.py pergunta.m4a --idioma pt --saida resposta.mp3
```

O Whisper detecta o idioma da gravação. Use `--idioma en` ou `--idioma es`, por exemplo, para pedir a resposta em inglês ou espanhol. O idioma padrão da resposta é português. O terminal mostra a transcrição e a resposta. Abra o MP3 em um reprodutor de áudio.

O assistente usa `whisper-1` para transcrição e `gpt-4.1-mini` para resposta. A variável opcional `OPENAI_MODEL` permite escolher outro modelo compatível com a Responses API. Cada execução trata uma pergunta por arquivo e requer internet. A gravação é enviada à OpenAI, e o texto da resposta é enviado ao serviço usado pelo gTTS. As chamadas à OpenAI podem gerar cobrança na conta associada à chave.

[Transcrição com a API da OpenAI](https://platform.openai.com/docs/guides/speech-to-text) · [gTTS](https://gtts.readthedocs.io/en/latest/module.html)
