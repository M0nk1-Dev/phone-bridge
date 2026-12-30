# PhoneBridge

[English](README.md) | Português

O PhoneBridge é um pequeno aplicativo que fica na bandeja do Windows e permite controlar o celular Android sem precisar pegar nele.

Criei o projeto para ter alguns comandos do ADB sempre à mão e facilitar o acesso ao scrcpy no dia a dia.

## O que dá para fazer

- Verificar se o celular está conectado
- Ligar e desligar a tela
- Ajustar o brilho e o volume
- Voltar ou ir para a tela inicial
- Abrir o scrcpy para espelhar a tela do celular

## Requisitos

- Windows
- Python 3.13+
- [uv](https://docs.astral.sh/uv/)
- [ADB](https://developer.android.com/tools/releases/platform-tools)
- [scrcpy](https://github.com/Genymobile/scrcpy)

Certifique-se de que o `adb` e o `scrcpy` estejam disponíveis no PATH do Windows.

## Como usar

Ative a depuração USB no celular, conecte-o ao computador e aceite a solicitação de autorização.

Para conferir se está tudo certo com a conexão, execute:

```sh
adb devices
```

Na pasta do projeto, instale as dependências e inicie o aplicativo:

```sh
uv sync
uv run python -m phone_bridge.main
```

O ícone do PhoneBridge vai aparecer na bandeja do Windows.

## Iniciar com o Windows

Execute o `install-startup.bat` uma vez para que o PhoneBridge inicie automaticamente ao entrar no Windows.

O script cria um atalho na pasta de inicialização do usuário. Se mudar o projeto de lugar, basta executar o script novamente.

Para desativar, pressione `Win + R`, digite `shell:startup` e exclua o atalho `PhoneBridge.lnk`.

## Personalização

Você pode alterar os comandos do ADB e as opções do scrcpy diretamente em [commands.py](src/phone_bridge/commands.py).
