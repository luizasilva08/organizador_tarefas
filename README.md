Resumo: este é um organizador de tarefas minimalista desenvolvido em Python, projetado para quem busca produtividade direta no terminal sem distrações visuais. O script permite que o usuário adicione novas pendências, visualize a lista completa de afazeres e remova itens já finalizados de forma rápida, garantindo uma gestão pessoal leve e eficiente.

# 📝 To-Do List CLI (Python)

Uma aplicação de lista de tarefas simples e eficiente que roda diretamente no terminal. Este projeto foi desenvolvido para facilitar a organização pessoal através de uma interface de linha de comando (CLI) intuitiva.

## 📋 Sumário

* [Sobre o Projeto](https://www.google.com/search?q=%23-sobre-o-projeto)
* [Funcionalidades](https://www.google.com/search?q=%23-funcionalidades)
* [Tecnologias Utilizadas](https://www.google.com/search?q=%23-tecnologias-utilizadas)
* [Como Executar](https://www.google.com/search?q=%23-como-executar)
* [Estrutura do Código](https://www.google.com/search?q=%23-estrutura-do-c%C3%B3digo)
* [Possíveis Melhorias](https://www.google.com/search?q=%23-poss%C3%ADveis-melhorias)

---

## 💻 Sobre o Projeto

Este é um script Python que permite ao usuário gerenciar uma lista dinâmica de tarefas. Ele utiliza conceitos fundamentais de programação, como **listas**, **funções**, **estruturas de repetição** e **tratamento de erros** (`try/except`).

O objetivo principal é oferecer uma ferramenta leve que não exige interface gráfica para funcionar, sendo ideal para estudos de lógica de programação.

## ✨ Funcionalidades

O sistema oferece quatro operações principais:

1. **Adicionar Tarefa:** Permite inserir uma nova string na lista de afazeres.
2. **Visualizar Tarefas:** Exibe a lista numerada de todas as tarefas salvas.
3. **Remover Tarefa:** Exclui uma tarefa específica baseada no seu número de índice.
4. **Sair:** Encerra o loop do programa com segurança.

---

## 🛠 Tecnologias Utilizadas

| Tecnologia | Descrição |
| --- | --- |
| **Python 3.x** | Linguagem de programação principal. |
| **Terminal/Console** | Interface de interação com o usuário. |

---

## 🚀 Como Executar

### Pré-requisitos

* Ter o Python instalado em sua máquina (versão 3.6 ou superior recomendada).

### Passo a Passo

1. **Clone ou copie o código:**
Crie um arquivo chamado `main.py` e cole o código fornecido.
2. **Abra o terminal:**
Navegue até a pasta onde o arquivo foi salvo.
3. **Execute o programa:**
```bash
python main.py

```



---

## 🏗 Estrutura do Código

O código é organizado de forma modular para facilitar a manutenção:

* `tarefas = []`: Nossa "memória" temporária (uma lista global).
* `adicionar(tarefa)`: Insere novos itens no final da lista.
* `visualizar()`: Percorre a lista usando `enumerate()` para gerar a numeração automática.
* `remover(indice)`: Utiliza o método `.pop()` para remover itens. Note que o código trata o índice (ajustando de "humano" para "computacional", subtraindo 1).
* `while True`: O coração do programa, que mantém o menu ativo até que o usuário decida sair.

---

## 🤝 Contribuição

Sinta-se à vontade para fazer um fork deste projeto e adicionar novas funcionalidades, como:

* Salvar as tarefas em um arquivo `.txt` ou `.json`.
* Adicionar data e prioridade às tarefas.
* Editar tarefas já existentes.
