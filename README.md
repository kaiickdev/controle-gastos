# Controle de Gastos em Python

Projeto desenvolvido em Python para praticar lógica de programação, listas, estruturas de repetição, tratamento de exceções e versionamento com Git e GitHub.

## Funcionalidades

- Registro de múltiplos gastos: armazena os valores digitados em uma lista para gerar o resumo ao final.
- Suporte a vírgula e ponto: converte valores decimais digitados com vírgula para ponto antes do cálculo.
- Validação de valores: impede o registro de números menores ou iguais a zero e exibe um aviso ao usuário.
- Tratamento de erros de entrada: utiliza blocos `try` e `except` para evitar que o programa encerre caso seja digitado um valor inválido.
- Opção de cancelamento: permite cancelar a operação sem exibir o resumo final.
- Resumo dos gastos: calcula e mostra quantidade, total, média, maior e menor valor com duas casas decimais, além de avisar caso nenhum gasto tenha sido registrado.

## Tecnologias Utilizadas

- Python
- Git e GitHub

## Como Executar

Com o Python 3 instalado, execute os comandos abaixo no terminal:

```bash
git clone https://github.com/kaiickdev/controle-gastos.git
cd controle-gastos
python gastos.py
```

*(Caso o comando `python` não funcione no seu sistema, use `python3`.)*
