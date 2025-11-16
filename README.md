# Desafio de Automação Digital – Inspeção e Armazenamento de Peças

Este projeto é um protótipo simples em Python que simula um sistema de inspeção automática de peças em uma linha de produção industrial. O programa aplica regras de qualidade, organiza peças aprovadas em caixas e gera relatórios consolidados.

## 🎯 Objetivo do Sistema
- Receber dados da peça (ID, peso, cor, comprimento)
- Avaliar se está **aprovada** ou **reprovada**
- Armazenar peças aprovadas em caixas de **capacidade 10**
- Fechar caixa automaticamente ao atingir 10 peças
- Gerar relatório final com:
  - Total aprovadas
  - Total reprovadas + motivos
  - Caixas usadas

## 🚀 Como Executar
1. Instale o Python (3.8+)
2. Baixe o arquivo: `inspecao.py`
3. Rode no terminal:
```
python inspecao.py
```

## 📌 Menu do Sistema
- **1 — Cadastrar nova peça**  
O usuário digita ID, peso, cor e comprimento.  
O sistema avalia automaticamente as regras.

- **2 — Listar peças**  
Mostra todas as peças cadastradas com status.

- **3 — Remover peça**  
Remove o ID da lista e da caixa (se existir).

- **4 — Listar caixas**  
Mostra caixas abertas e fechadas (10 peças).

- **5 — Gerar relatório final**

- **6 — Sair**

## 🧪 Exemplos de Entrada
ID: P001\
Peso: 100\
Cor: azul\
Comprimento: 15\
Resultado: Aprovada

ID: P002\
Peso: 110\
Cor: amarelo\
Comprimento: 8\
Resultado: Reprovada (peso e comprimento fora do limite, cor inválida)

## ✔️ Regras de Qualidade
- Peso: **95g a 105g**
- Cor: **azul** ou **verde**
- Comprimento: **10cm a 20cm**

## 📦 Regras das Caixas
- Caixa comporta **10 peças aprovadas**
- Ao completar 10, ela é marcada como **fechada**
- Uma nova caixa é aberta automaticamente

## 📚 Observações
O projeto usa apenas:
- listas
- dicionários
- funções básicas
- menu com `while`
