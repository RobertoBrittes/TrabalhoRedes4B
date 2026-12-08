# Calculadora de Máscara de Rede IPv4

Trabalho de **Redes de Computadores** (4º bimestre)

**Alunos:**
- Roberto Brittes Gebauer
- Saulo Gabriel dos Santos Souza

---

## Como executar

Requisito: Docker instalado.

A imagem está publicada no Docker Hub, então não é preciso baixar o código:

```bash
docker run -p 8501:8501 rbrittes/t4redes-roberto-saulo:latest
```

Depois, acesse `http://localhost:8501`.

Para encerrar, pressione `Ctrl + C` no terminal.

---

## Como usar

1. No campo **Insira o endereço IP**, digite um IPv4. Exemplo: `192.168.246.113`
2. No campo **Insira a Máscara de Rede**, digite a máscara em decimal (`255.255.255.0`) ou em prefixo (`/24`).
3. Pressione **Enter** para ver o resultado.

### Exemplo

Entrada:

```
IP:      192.168.246.113
Máscara: /24
```

Saída:

```
IP em binário:         11000000.10101000.11110110.01110001
Máscara em prefixo:    /24
Máscara em decimal:    255.255.255.0
Máscara em binário:    11111111.11111111.11111111.00000000
Endereço de rede:      192.168.246.0
Endereço de broadcast: 192.168.246.255
Quantidade de hosts:   254
Hosts:                 192.168.246.1 a 192.168.246.254
```

### Casos especiais

- **/31**: não há endereço de rede nem de broadcast; os 2 endereços são hosts.
- **/32**: endereço único (host único).

---

## Estrutura do projeto

```
.
├── main.py
├── Dockerfile
└── README.md
```
