# Simulador URM — Guia Completo do Projecto

## 1. O que é uma URM?

**URM** significa **Unlimited Register Machine** (Máquina de Registo Ilimitado). É um modelo teórico de computação usado em disciplinas de Teoria da Computação para demonstrar o que é possível calcular.

Imagina uma máquina muito simples que tem:
- **Registos** (gavetas numeradas R1, R2, R3, ...) que guardam números inteiros. Numa URM os registos são "ilimitados" — há tantos quantos forem precisos (na prática, este simulador mostra os que o programa usa).
- Um **programa** que é uma lista de instruções numeradas (linha 1, linha 2, linha 3, ...).
- Um **ponteiro de programa (PC)** que diz qual é a próxima linha a executar.

Tudo o que a máquina faz é muito básico, mas com estas instruções simples é possível calcular qualquer função matemática (somas, multiplicações, factoriais, etc.).

### As 4 instruções básicas

| Instrução | O que faz | Exemplo |
|-----------|-----------|---------|
| `Z(n)` | **Zero** — coloca o valor 0 no registo Rn | `Z(3)` → R3 = 0 |
| `S(n)` | **Sucessor** — soma 1 ao registo Rn | `S(2)` → R2 = R2 + 1 |
| `T(m, n)` | **Transferência** — copia o valor de Rm para Rn | `T(1, 2)` → R2 = R1 |
| `J(m, n, q)` | **Salto** — se Rm == Rn, salta para a linha q | `J(2, 3, 8)` → vai para a linha 8 se R2 == R3 |

**Convenção importante:** o resultado final de um programa fica sempre no registo **R1**.

---

## 2. Como executar o projecto

### Requisitos
- Python 3
- PyQt5 (`pip install PyQt5`)

### Arrancar a aplicação
```bash
python main.py
```

Isso abre a janela principal com o simulador.

---

## 3. Visão geral do funcionamento

A aplicação funciona em 3 camadas, que se ligam entre si:

1. **Interface gráfica (UI)** — as janelas, botões, editor, logs, tabelas. Feita com PyQt5.
2. **Motor URM** — a parte que realmente "executa" o programa: a `URMMachine`.
3. **Geradores e avaliadores** — o código que cria programas URM automaticamente a partir de operações ou expressões matemáticas.

O utilizador escreve (ou gera) um programa URM, define os valores iniciais nos registos, e depois:
- **Executar** — corre o programa todo de uma vez (rápido).
- **Passo a Passo** — corre instrução a instrução, para ver exactamente o que acontece em cada linha.

---

## 4. Os ficheiros do projecto (e o que cada um representa)

```
TC_Maquina_URM/
├── main.py                    → ponto de entrada (arranca a aplicação)
├── machine.py                 → o "motor" URM (executa os programas)
├── functions.py               → fábrica das instruções Z, S, T, J
├── program_generator.py       → gera programas URM para operações
├── expression_evaluator.py    → avalia expressões matemáticas via URM
├── config.py                  → cores, estilos e exemplos pré-definidos
├── urm_interface.ui           → desenho da janela (Qt Designer)
├── exemplos_algoritmos.md     → explicação dos algoritmos em linguagem URM
├── README.md                  → este documento
├── "Projecto TC URM 2026.pdf" → enunciado do trabalho
└── ui/
    ├── main_window.py         → janela principal (toda a lógica da interface)
    ├── editor.py              → editor de texto com realce de sintaxe
    ├── highlighter.py         → pinta as instruções URM com cores
    └── register_cell.py       → "celula" visual de um registo (R1, R2, ...)
```

### main.py — O arranque
É o ficheiro mais pequeno. Apenas cria a aplicação Qt, aplica o estilo visual e mostra a janela principal. É por ele que tudo começa (`python main.py`).

### machine.py — O "cérebro" da URM
Contém a classe `URMMachine`. É aqui que as instruções são verdadeiramente executadas:

- `reset()` — limpa tudo (programa, registos, contador).
- `load_program(texto)` — recebe o código URM como texto, ignora comentários (`//` e `#`), e converte cada linha numa instrução estruturada.
- `_parse_instruction(linha)` — usa expressões regulares para ler uma linha como `Z(3)`, `T(1,2)`, `J(2,3,8)`, etc.
- `step()` — executa **uma** instrução de cada vez e devolve um dicionário com toda a informação: que registo mudou, se houve salto, o novo PC, uma descrição em português, etc.
- `run_until_halt(max_steps)` — executa `step()` em ciclo até o programa terminar (ou até um limite de passos, para evitar ciclos infinitos).
- `set_initial_registers(dic)` — define valores iniciais para os registos antes de começar.

**Porque é importante:** o `step()` é o coração do simulador. Ele devolve descrições como `"S(2) — R2 += 1 (agora 3)"` que a interface mostra no log e usa para pintar a linha actual e destacar o registo que mudou.

### functions.py — Fábrica de instruções
Classe `URMFunctions` com 4 métodos estáticos: `Z(n)`, `S(n)`, `T(m,n)`, `J(m,n,q)`. Cada um apenas devolve a string no formato certo, ex. `URMFunctions.Z(3)` devolve `"Z(3)"`. São usadas pelos botões de inserção rápida da interface (para não o utilizador ter de escrever à mão).

### program_generator.py — O "compilador" de operações
Classe `URMGenerator`. Dado uma operação (`+`, `×`, `-`, `÷`, `^`, `!`, `fibonacci`, `raiz`, `máximo`, `mdc`, `igual`, `menor`, `primo`, `quad`, `par`, `media`, `soma3`) e um número de operandos, devolve um **programa URM completo** em texto.

Exemplos de métodos:
- `generate_sum(n)` — gera um programa que soma n valores. Usa um registo "temporário" como contador e um ciclo `J` para somar.
- `generate_mul(n)` — multiplicação por **soma repetida**: um ciclo dentro de outro (loop externo conta quantas vezes, loop interno soma).
- `generate_power()` — potenciação por multiplicação repetida.
- `generate_fact()` — factorial.
- `generate_gcd()` — MDC (algoritmo de Euclides).
- `generate_eq()`, `generate_lt()`, `generate_prime()`, etc. — funções que devolvem 0 ou 1 (verdadeiro/falso).

O método `generate(operation, n)` é o ponto de entrada único: escolhe o gerador certo conforme a operação.

### expression_evaluator.py — A "calculadora" URM
Classe `ExpressionEvaluator`. Quando o utilizador escreve algo como `2+3×4` na calculadora e carrega em **Gerar Código**:

1. `validate()` — verifica se a expressão tem sintaxe válida (sem caracteres estranhos, parênteses equilibrados, operadores bem posicionados).
2. `tokenize()` — parte a expressão em "peças": números e operadores. Também converte `*` em `×`.
3. `to_rpn()` — usa o algoritmo **Shunting-yard** para converter a expressão normal (infixa, ex: `2 + 3`) para notação polaca inversa (ex: `2 3 +`), respeitando a precedência dos operadores (× antes de +, etc.).
4. `_generate_and_run()` — para cada sub-operação, **gera um programa URM**, carrega-o na máquina, define os registos iniciais, executa até ao fim e devolve o resultado. Guarda o último programa e os registos iniciais/finais.
5. `evaluate()` — junta tudo e devolve o resultado final.

**O truque:** o resultado de cada sub-operação é usado como operando da seguinte. E o último programa gerado é carregado no editor para o utilizador poder vê-lo e executá-lo passo a passo.

### config.py — Configuração e exemplos
Contém:
- **`C`** — um dicionário de cores do tema escuro (fundo, texto, botões, etc.).
- **`DARK_STYLESHEET`** — a folha de estilos CSS do Qt que define o visual de toda a aplicação (botões, tabelas, barras de scroll, abas...).
- **`INSTR_COLOR`** — cores para cada instrução: Z=vermelho, S=verde, T=azul, J=laranja.
- **`EXAMPLES`** — um dicionário gigante com dezenas de programas URM prontos (soma, multiplicação, factorial, seno, cosseno, etc.), cada um com o código e uma descrição.

### urm_interface.ui — O desenho da janela
É um ficheiro XML criado com o **Qt Designer**. Define a estrutura visual base: separadores (abas), botões principais (Executar, Passo a Passo, Stop, Reset), zonas para registos, tabela de programa, editor, área de logs. O `main.py` carrega este ficheiro e depois a interface substitui alguns widgets por versões melhoradas (como o editor com realce).

### ui/main_window.py — A janela principal (a maior peça)
Classe `MainWindow`. É onde toda a lógica da interface vive:

- **Constrói e estiliza** todos os painéis (cabeçalho, registos, calculadora, exemplos).
- **Liga os botões** aos métodos: `Executar` → `_run_program`, `Passo a Passo` → `_step_program`, `Stop` → `_stop_program`, `Reset` → `_reset_program`.
- `_load_current_program()` — pega no texto do editor, carrega na máquina e lê os valores dos registos da interface como valores iniciais.
- `_apply_step_result()` — recebe o resultado de um passo e mostra no log, destaca a linha actual e pinta o registo que mudou.
- `_replace_register_frames()` — cria dinamicamente as células dos registos conforme o programa carregado (se o programa usa até R4, mostra R1–R4; se usa até R10, mostra R1–R10).
- `_generate_expression_code()` — trata do botão **Gerar Código** da calculadora.
- `_generate_from_operation()` — gera o programa a partir do separador "Operações" (escolher operação + valores).

### ui/editor.py — Editor de código
Um `QPlainTextEdit` personalizado com:
- Fonte monospace e o exemplo inicial no texto de ajuda.
- **Realce sintáctico** (via `URMHighlighter`).
- Destaque da **linha actual** (a linha onde está o cursor fica com fundo azulado).

### ui/highlighter.py — Pintor de código
Classe `URMHighlighter` (usa `QSyntaxHighlighter` do Qt). Define regras com expressões regulares que pintam as instruções Z, S, T, J com as suas cores, os números a azul-claro, e os comentários a cinzento-itálico.

### ui/register_cell.py — Célula de registo
Classe `RegisterCell`. Representa um registo individual na interface: uma caixinha com o nome (`R1`) e um campo editável com o valor. Tem 3 estados visuais:
- `idle` — normal.
- `changed` — o registo mudou nesta instrução (borda amarela).
- `active` — o registo está a ser usado agora (borda azul).

---

## 5. Fluxo típico de utilização

### Cenário 1 — Usar um exemplo pronto
1. Clicar numa operação no separador **Exemplos** (ex: "f(x,y) = x + y — Soma").
2. Carregar em **Carregar Exemplo** → o código aparece no editor.
3. Definir os valores iniciais nos registos (ex: R2=5, R3=7).
4. Carregar em **Executar** → a máquina corre tudo e o resultado aparece em R1.
5. (Opcional) Carregar em **Passo a Passo** para ver instrução a instrução.

### Cenário 2 — Gerar código para uma operação
1. Separador **Operações**: escolher a operação (ex: `+`), o número de operandos, e definir os valores.
2. Carregar em **Gerar Código** → o programa é criado, aparece no editor, e os registos iniciais são preenchidos automaticamente.
3. Carregar em **Executar** (ou **Passo a Passo**) para correr.

### Cenário 3 — Calculadora de expressões
1. Separador **Calculadora**: escrever uma expressão como `2+3×4` ou `5!`.
2. Carregar em **Gerar Código** → a aplicação decompõe a expressão, gera o código URM para cada parte, executa tudo, mostra o resultado no log e deixa o último programa no editor.
3. O resultado da expressão fica registado no log (ex: `--- RESULTADO: 2+3×4 = 14`).

---

## 6. Como a máquina "sabe" executar

Quando carregas em **Executar**:
1. `_run_program()` é chamado.
2. `_load_current_program()` lê o texto do editor e chama `machine.load_program(texto)`, que converte o texto em instruções.
3. Lê os valores actuais das células de registo e define-os como **registos iniciais**.
4. `machine.run_until_halt()` chama `step()` repetidamente até o programa terminar.
5. O PC avança por cada instrução; quando o PC sai do intervalo de linhas do programa, a máquina termina (`halted = True`).
6. O resultado fica em R1 e é mostrado na interface.

Quando carregas em **Passo a Passo**:
1. Chama `step()` **uma única vez**.
2. `_apply_step_result()` mostra no log a descrição do passo, destaca a linha executada e pinta de amarelo o registo que mudou.
3. Cada clique executa mais uma linha.

---

## 7. Resumo: quem chama quem

```
main.py
   └── ui/main_window.py  (MainWindow — a janela)
          ├── machine.py          (URMMachine — executa instruções)
          ├── functions.py        (URMFunctions — cria strings Z/S/T/J)
          ├── program_generator.py(URMGenerator — gera programas)
          ├── expression_evaluator.py (ExpressionEvaluator — calcula expressões)
          ├── config.py           (cores, estilos, exemplos)
          └── ui/
               ├── editor.py      (URMEditor — editor com realce)
               ├── highlighter.py (URMHighlighter — pinta o código)
               └── register_cell.py (RegisterCell — célula visual de registo)
```

**Em poucas palavras:** a interface mostra o estado da máquina e permite controlá-la; a máquina é quem efectivamente executa as instruções; os geradores criam programas automáticos para não teres de escrever tudo à mão.
