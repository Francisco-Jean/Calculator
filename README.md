# 🧮 Calculadora com Interface Gráfica em Python

Uma calculadora simples desenvolvida em **Python** com **Tkinter**, biblioteca padrão para interfaces gráficas.  
Este projeto foi criado para fins de estudo e prática de programação orientada a eventos e GUI.

---

## 🚀 Funcionalidades

- Operações básicas: **adição (+)**, **subtração (-)**, **multiplicação (*)**, **divisão (/)**  
- Suporte a números decimais  
- Botão **C** para limpar o visor  
- Botão **=** para calcular a expressão  
- Exibe `"Erro"` quando a expressão é inválida  
- Interface simples e responsiva

---

## 🧩 Tecnologias Utilizadas

- 🐍 **Python 3**
- 🪟 **Tkinter** (biblioteca gráfica padrão do Python)

---

## 📁 Estrutura do Projeto

```
calculadora/
├── calculadora.py   # Código principal da aplicação
└── README.md        # Documentação do projeto
```

---

## ⚙️ Como Executar o Projeto

1. **Clone este repositório**
   ```bash
   git clone https://github.com/<seu-usuario>/calculadora-python.git
   ```

2. **Entre na pasta do projeto**
   ```bash
   cd calculadora-python
   ```

3. **Execute o arquivo principal**
   ```bash
   python calculadora.py
   ```

> 💡 Certifique-se de ter o **Python 3.x** instalado em seu sistema.

---

## 🧠 Lógica do Projeto

A interface é composta por:
- Um **visor (`Entry`)**, onde as expressões e resultados são exibidos.
- Vários **botões (`Button`)** organizados em linhas, representando números e operadores.
- Cada botão dispara a função `click()` ao ser pressionado.

### Função principal:
- Se o botão for `=`, o programa avalia a expressão usando `eval()`.
- Se for `C`, limpa o visor.
- Caso contrário, adiciona o texto do botão ao visor atual.

---

## 💻 Exemplo de Uso

```text
Entrada: 7 + 3 * 2
Saída:   13
```

---

## ⚠️ Aviso de Segurança

> O projeto usa a função `eval()` para avaliar as expressões.
>  
> Isso é suficiente para fins didáticos, mas **não deve ser usado em aplicações reais**, pois `eval` pode executar código arbitrário.  
>  
> Em versões futuras, recomenda-se implementar um parser próprio para cálculos seguros.

---

## 🌟 Possíveis Melhorias Futuras

- Suporte a **atalhos de teclado** (Enter, Backspace, etc.)
- Adição de botão **←** (apagar último número)
- Tema **escuro**
- Funções avançadas (%, √, x², etc.)
- Avaliação segura (sem `eval()`)

---

## ✨ Autor

👤 **Abner Castro**  
📧 [castroabenr93@gmail.com]  
💼 [https://github.com/AbnerDeCastro]

---