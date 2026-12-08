# Calculadora de Sub-redes IPv4

Trabalho T4 da disciplina de Redes de Computadores.

Aplicação web feita em Python com Streamlit. O usuário informa um endereço IPv4 e a máscara de rede, e a aplicação mostra as informações da rede a que o endereço pertence. Todos os cálculos são feitos com operações sobre os bits do endereço e da máscara, sem bibliotecas prontas de IP.

**Integrantes:** Roberto Brittes Gebauer, Saulo Gabriel dos Santos Souza

## Entrada

- **Endereço IPv4** em notação decimal pontuada (ex.: `172.16.45.200`)
- **Máscara de rede** em notação de prefixo (ex.: `/20`) ou decimal pontuada (ex.: `255.255.240.0`)

## Saída

- Endereço IP em binário
- Máscara em prefixo, em decimal e em binário
- Endereço da rede
- Endereço de broadcast
- Quantidade de hosts
- Faixa de endereços utilizáveis por hosts

Redes /31 e /32 são tratadas como exceções: não têm endereço de rede nem de broadcast. Entradas inválidas (octeto fora de 0–255, prefixo fora de 0–32, máscara com bits 1 não contíguos) são recusadas com mensagem de erro.

## Como executar (imagem do Docker Hub)

1. Baixe a imagem:

   ```bash
   docker pull sauloifpr2009/calculadora-subredes:1.0
   ```

2. Execute o container:

   ```bash
   docker run -p 8501:8501 sauloifpr2009/calculadora-subredes:1.0
   ```

3. Abra no navegador: **http://localhost:8501**

Para encerrar, pressione `Ctrl+C` no terminal.

> O `-p 8501:8501` liga a porta 8501 do computador à porta 8501 do container, onde o Streamlit está rodando.

## Como gerar a imagem a partir do código-fonte

Na pasta do projeto (onde está o `Dockerfile`):

```bash
docker build -t sauloifpr2009/calculadora-subredes:1.0 .
docker run -p 8501:8501 sauloifpr2009/calculadora-subredes:1.0
```

## Exemplo

Entrada: endereço `172.16.45.200`, máscara `/20`

```
IP em binário: 10101100.00010000.00101101.11001000
Máscara em prefixo: /20
Máscara em decimal: 255.255.240.0
Máscara em binário: 11111111.11111111.11110000.00000000
Endereço de rede: 172.16.32.0
Endereço de broadcast: 172.16.47.255
Quantidade de hosts: 4094
Hosts: 172.16.32.1 a 172.16.47.254
```

## Estrutura do projeto

```
├── main.py          
├── requirements.txt  
├── Dockerfile       
└── README.md
```