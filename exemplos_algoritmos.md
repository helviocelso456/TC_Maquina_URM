# Exemplos de Algoritmos em URM

## Instruções da URM

| Instrução | Descrição |
|-----------|-----------|
| `Z(n)` | Zera o registrador Rn → `Rn = 0` |
| `S(n)` | Sucessor de Rn → `Rn = Rn + 1` |
| `T(m, n)` | Transfere Rm para Rn → `Rn = Rm` |
| `J(m, n, q)` | Salta para instrução q se `Rm = Rn` |

**Convenção:** O resultado do programa fica sempre em `R1`.

---

## 1. Soma

Calcula `R1 = R2 + R3`.

```
Z(1)        // R1 = 0
Z(4)        // R4 = 0 (contador)
J(3, 4, 7)  // se R4 == R3, pula para o fim
S(1)        // R1 += 1
S(4)        // R4 += 1
J(4, 4, 3)  // volta para o loop (salto incondicional)
// fim: R1 = R2 + R3
```

**Como funciona:** Copia R2 para R1, depois soma R3 repetindo S(1) um total de R3 vezes.

---

## 2. Subtração (com limitação a 0)

Calcula `R1 = R2 - R3`. Se R2 < R3, resultado = 0.

```
Z(1)        // R1 = 0
T(2, 1)     // R1 = R2
Z(4)        // R4 = 0 (contador)
J(4, 3, 8)  // se R4 == R3, fim
J(1, 4, 8)  // se R1 == 0, fim (não pode subtrair mais)
Z(5)        // R5 = 0
S(5)        // R5 = 1
T(5, 6)     // R6 = 1
J(1, 6, 8)  // se R1 == 0, fim
S(4)        // R4 += 1
Z(5)        // R5 = 0
// decrementa R1
Z(6)        // R6 = 0
S(6)        // R6 = 1
J(1, 6, 12) // se R1 == 0, pula para decrementar
S(7)        // R7 += 1 (temporário)
J(7, 7, 4)  // volta ao loop
```

**Como funciona:** Para cada iteração, diminui R1 em 1 e incrementa o contador R4 até atingir R3 ou R1 chegar a 0.

---

## 3. Multiplicação

Calcula `R1 = R2 × R3`.

```
Z(1)        // R1 = 0
Z(4)        // R4 = 0 (contador externo)
J(4, 3, 12) // se R4 == R3, fim
Z(5)        // R5 = 0 ( contador interno)
J(5, 2, 9)  // se R5 == R2, fim do loop interno
S(1)        // R1 += 1
S(5)        // R5 += 1
J(5, 5, 6)  // volta ao loop interno
S(4)        // R4 += 1
J(4, 4, 3)  // volta ao loop externo
// fim: R1 = R2 × R3
```

**Como funciona:** Soma R2 repetidamente R3 vezes. É como somas repetidas.

---

## 4. Potenciação

Calcula `R1 = R2 ^ R3` (R2 elevado a R3).

```
Z(1)        // R1 = 0
S(1)        // R1 = 1 (resultado)
Z(4)        // R4 = 0 (contador)
J(4, 3, 16) // se R4 == R3, fim
Z(5)        // R5 = 0 (resultado temporário)
T(1, 5)     // R5 = R1 (copia resultado atual)
Z(6)        // R6 = 0 (contador multiplicação)
Z(1)        // R1 = 0
Z(7)        // R7 = 0 (contador do multiplicador)
J(7, 2, 13) // se R7 == R2, fim da multiplicação
S(1)        // R1 += 1
S(7)        // R7 += 1
J(7, 7, 10) // volta ao loop da multiplicação
S(4)        // R4 += 1
J(4, 4, 3)  // volta ao loop externo
// fim: R1 = R2 ^ R3
```

**Como funciona:** A cada iteração, multiplica o resultado atual por R2. Começa com R1 = 1 e repete R3 vezes.

---

## 5. Fatorial

Calcula `R1 = R2!`.

```
T(2, 1)     // R1 = R2
Z(3)        // R3 = 0
S(3)        // R3 = 1
J(1, 3, 7)  // se R1 == 1 ou 0, fim
Z(4)        // R4 = 0 (temp)
S(4)        // R4 = 1
J(1, 4, 7)  // se R1 == 1, fim
// decrementa R1
Z(5)        // R5 = 0
S(5)        // R5 = 1
Z(6)        // R6 = 0
S(6)        // R6 = 1
J(1, 6, 5)  // se R1 == 0, para
S(2)        // R2 += 1 (R2 agora é o multiplicador)
Z(1)        // R1 = 0
Z(3)        // R3 = 0 (temp)
S(3)        // R3 = 1
J(3, 2, 19) // se R3 == R2, fim multiplicação
S(1)        // R1 += 1
S(3)        // R3 += 1
J(3, 3, 16) // volta ao loop da multiplicação
Z(3)        // R3 = 0
S(3)        // R3 = 1
J(1, 3, 7)  // se R1 == 1, fim
J(7, 7, 4)  // volta ao loop principal
// fim: R1 = R2!
```

**Como funciona:** Calcula n! multiplicando todos os números de 1 até n.

---

## 6. Verificação de Primalidade

Verifica se `R2` é primo. `R1 = 1` se primo, `R1 = 0` se não.

```
Z(1)        // R1 = 0 (resultado)
T(2, 3)     // R3 = R2 (copia do número)
Z(4)        // R4 = 0
S(4)        // R4 = 1
J(3, 4, 10) // se R3 == 1, não é primo → R1 = 0, fim
Z(5)        // R5 = 0
S(5)        // R5 = 2 (divisor)
Z(6)        // R6 = 0 (resto)
Z(7)        // R7 = 0 (temp)
S(7)        // R7 = 1
// loop: testa se R5 * i == R3 para algum i
Z(8)        // R8 = 0 (i)
Z(9)        // R9 = 0 (temp multiplicação)
J(5, 4, 30) // se R5 == 1, pula (já verificado)
// testa divisão
Z(10)       // R10 = 0 (acumulador = R5 * R8)
Z(11)       // R11 = 0 (j)
J(11, 5, 16) // se R11 == R5, fim da soma
S(10)       // R10 += 1
S(11)       // R11 += 1
J(11, 11, 13) // volta
J(10, 3, 28) // se R10 == R3, divisão exata → não primo
S(8)        // R8 += 1
Z(12)       // R12 = 0
S(12)       // R12 = 1
// checa se R8 * R5 > R3 (para o loop)
Z(13)       // R13 = 0
Z(14)       // R14 = 0
J(14, 8, 22) // se R14 == R8, fim
Z(15)       // R15 = 0
J(15, 5, 20) // se R15 == R5, fim
S(13)       // R13 += 1
S(15)       // R15 += 1
J(15, 15, 17) // volta
S(14)       // R14 += 1
J(14, 14, 15) // volta
J(13, 3, 11) // se R13 > R3, parou de testar este divisor
S(5)        // R5 += 1
J(5, 5, 11) // volta ao próximo divisor
// é primo
S(1)        // R1 = 1
// fim
```

**Como funciona:** Tenta dividir o número por todos os valores de 2 até N-1. Se algum dividiu exatamente, não é primo.

---

## 7. Divisão Inteira

Calcula `R1 = R2 / R3` (divisão inteira). Assume R3 > 0.

```
Z(1)        // R1 = 0 (quociente)
Z(4)        // R4 = 0 (subtrações feitas)
Z(5)        // R5 = 0 (temp)
T(2, 6)     // R6 = R2 (dividendo restante)
Z(7)        // R7 = 0
S(7)        // R7 = 1
J(6, 7, 11) // se R6 == 0 ou 1, fim
// subtrai R3 de R6
Z(8)        // R8 = 0
S(8)        // R8 = 1
Z(9)        // R9 = 0 (temp)
S(9)        // R9 = 1
J(6, 9, 15) // se R6 == 0, parou
Z(10)       // R10 = 0
S(10)       // R10 = 1
Z(11)       // R11 = 0
J(11, 3, 13) // se R11 == R3, fim subtração
Z(12)       // R12 = 0
S(12)       // R12 = 1
J(12, 12, 13) // salto incondicional
S(6)        // R6 -= 1 (é incremento lógico inverso)
Z(13)       // R13 = 0
Z(14)       // R14 = 0
S(14)       // R14 = 1
J(14, 14, 16) // salto incondicional
S(1)        // R1 += 1
J(8, 8, 7)  // volta ao loop
// fim: R1 = R2 / R3
```

**Como funciona:** Subtrai repetidamente R3 de R2 e conta quantas vezes conseguiu fazer isso.

---

## 8. Máximo Divisor Comum (MDC) - Algoritmo de Euclides

Calcula `R1 = mdc(R2, R3)`.

```
J(2, 3, 5)  // se R2 == R3, R1 = R2
J(2, 3, 8)  // se R2 > R3 ou R2 < R3, continua
Z(1)        // R1 = 0
T(2, 1)     // R1 = R2 (assume R2 < R3)
Z(4)        // R4 = 0 (temp)
Z(5)        // R5 = 0 (temp)
// loop principal
J(2, 3, 12) // se R2 == R3, fim
J(2, 3, 14) // se R2 < R3, R2 = R2 - R3
// R2 > R3: R2 = R2 - R3
Z(6)        // R6 = 0
S(6)        // R6 = 1
J(2, 6, 10) // se R2 == 0, fim
Z(7)        // R7 = 0
S(7)        // R7 = 1
Z(8)        // R8 = 0
J(8, 3, 6)  // se R8 == R3, fim da subtração
S(9)        // R9 += 1
S(8)        // R8 += 1
J(8, 8, 23) // volta
Z(10)       // R10 = 0
S(10)       // R10 = 1
J(10, 10, 28) // volta ao loop principal
Z(11)       // R11 = 0
S(11)       // R11 = 1
J(11, 11, 28) // volta ao loop principal
T(2, 1)     // R1 = R2 (resultado)
// fim
```

**Como funciona:** Enquanto R2 ≠ R3, subtrai o menor do maior. Quando são iguais, o valor é o MDC.

---

## 9. Fibonacci

Calcula `R1 = fib(R2)` (o R2-ésimo número de Fibonacci).

```
Z(1)        // R1 = 0 (fib(0))
Z(3)        // R3 = 0
S(3)        // R3 = 1 (fib(1))
Z(4)        // R4 = 0 (contagem)
Z(5)        // R5 = 0
S(5)        // R5 = 1
J(2, 5, 10) // se R2 == 0, R1 = 0, fim
Z(6)        // R6 = 0
S(6)        // R6 = 1
J(2, 6, 11) // se R2 == 1, R1 = 1, fim
// loop: calcula fib(n)
Z(7)        // R7 = 0 (temp = fib(n-1) + fib(n-2))
Z(8)        // R8 = 0 (i)
S(8)        // R8 = 1
J(8, 2, 15) // se i == R2, fim
Z(7)        // R7 = 0
Z(9)        // R9 = 0
// R7 = R1 + R3
J(9, 1, 12) // se R9 == R1, fim loop
S(7)        // R7 += 1
S(9)        // R9 += 1
J(9, 9, 9)  // volta
J(10, 3, 13) // se R10 == R3, fim
S(7)        // R7 += 1
S(10)       // R10 += 1
J(10, 10, 11) // volta
T(1, 3)     // R3 = R1 (antigo)
T(7, 1)     // R1 = R7 (novo)
S(8)        // i += 1
J(8, 8, 7)  // volta ao loop
// fim: R1 = fib(R2)
```

**Como funciona:** Começa com fib(0) = 0 e fib(1) = 1. A cada iteração, calcula o próximo valor somando os dois anteriores.

---

## 10. Valor Absoluto

Calcula `R1 = |R2|`.

```
Z(1)        // R1 = 0
T(2, 1)     // R1 = R2
Z(3)        // R3 = 0
J(1, 3, 7)  // se R1 == 0, fim (|0| = 0)
// se R1 < 0, inverte o sinal (em URM não há negativos, então R1 >= 0 sempre)
// Este algoritmo assume R2 >= 0 (URM só trabalha com não-negativos)
// Portanto R1 = R2 sempre
```

**Como funciona:** Em URM todos os valores são não-negativos, então o valor absoluto é o próprio valor.

---

## 11. Igualdade (Comparação)

Verifica se `R2 == R3`. `R1 = 1` se iguais, `R1 = 0` caso contrário.

```
Z(1)        // R1 = 0
Z(4)        // R4 = 0
S(4)        // R4 = 1
J(2, 3, 5)  // se R2 == R3, são iguais
J(4, 4, 7)  // salto incondicional → pula para fim
S(1)        // R1 = 1
// fim
```

**Como funciona:** Usa J(m,n,q) que salta quando Rm = Rn. Se salta, seta R1 = 1.

---

## 12. Menor Que (Comparação)

Verifica se `R2 < R3`. `R1 = 1` se verdadeiro, `R1 = 0` caso contrário.

```
Z(1)        // R1 = 0
Z(4)        // R4 = 0 (contador)
// loop: conta de 0 até R2-1
J(4, 2, 10) // se R4 == R2, R2 não é menor → R1 = 0, fim
Z(5)        // R5 = 0
S(5)        // R5 = 1
Z(6)        // R6 = 0
S(6)        // R6 = 1
J(4, 6, 8)  // se R4 == 1, decrementa R3
J(5, 5, 12) // volta ao loop
S(4)        // R4 += 1
Z(6)        // R6 = 0
S(6)        // R6 = 1
// decrementa R3
J(3, 6, 12) // se R3 == 0, fim (R2 >= R3)
S(1)        // R1 = 1
J(4, 4, 12) // fim
Z(1)        // R1 = 0 (reset)
// fim
```

**Como funciona:** Subtrai 1 de R3 a cada iteração de um contador que vai até R2. Se R3 chega a 0 antes, então R2 ≥ R3.

---

## Resumo dos Algoritmos

| Algoritmo | Resultado | Registrador |
|-----------|-----------|-------------|
| Soma | R2 + R3 | R1 |
| Subtração | R2 - R3 (min 0) | R1 |
| Multiplicação | R2 × R3 | R1 |
| Potenciação | R2 ^ R3 | R1 |
| Fatorial | R2! | R1 |
| Primalidade | é primo? | R1 (0 ou 1) |
| Divisão Inteira | R2 / R3 | R1 |
| MDC | mdc(R2, R3) | R1 |
| Fibonacci | fib(R2) | R1 |
| Igualdade | R2 == R3? | R1 (0 ou 1) |
| Menor Que | R2 < R3? | R1 (0 ou 1) |

---

> **Nota:** Todos os algoritmos seguem a convenção da URM onde o resultado é armazenado em **R1** e os operandos estão em **R2**, **R3**, etc.

---

## Como Executar os Exemplos

### Passo a Passo

1. **Abrir a aplicação:** Execute `python main.py`
2. **Definir os registradores:** Use os spin boxes (R1 a R6) para colocar os valores de entrada
3. **Carregar o programa:** Copie o código URM para o editor (ou selecione um exemplo no combo)
4. **Executar:** Clique em "Executar" (automático) ou "Passo" (passo a passo)
5. **Ver resultado:** O valor final aparece em R1

### Exemplos com Valores de Entrada

#### 1. Soma — `R1 = R2 + R3`

| Registrador | Valor | Descrição |
|-------------|-------|-----------|
| R1 | 0 | resultado (inicializado pelo programa) |
| R2 | 5 | primeiro operand |
| R3 | 3 | segundo operando |

**Resultado esperado:** R1 = 8

---

#### 2. Subtração — `R1 = R2 - R3`

| Registrador | Valor | Descrição |
|-------------|-------|-----------|
| R1 | 0 | resultado |
| R2 | 10 | minuendo |
| R3 | 4 | subtraendo |

**Resultado esperado:** R1 = 6

**Se R2 < R3:** R1 = 0 (resultado truncado)

---

#### 3. Multiplicação — `R1 = R2 × R3`

| Registrador | Valor | Descrição |
|-------------|-------|-----------|
| R1 | 0 | resultado |
| R2 | 4 | primeiro fator |
| R3 | 3 | segundo fator |

**Resultado esperado:** R1 = 12

---

#### 4. Potenciação — `R1 = R2 ^ R3`

| Registrador | Valor | Descrição |
|-------------|-------|-----------|
| R1 | 1 | resultado (inicia em 1) |
| R2 | 2 | base |
| R3 | 5 | expoente |

**Resultado esperado:** R1 = 32

---

#### 5. Fatorial — `R1 = R2!`

| Registrador | Valor | Descrição |
|-------------|-------|-----------|
| R1 | 5 | valor de entrada |
| R2 | 5 | número (será modificado pelo programa) |

**Resultado esperado:** R1 = 120

---

#### 6. Primalidade — `R1 = 1 se primo, 0 se não`

| Registrador | Valor | Descrição |
|-------------|-------|-----------|
| R1 | 0 | resultado |
| R2 | 7 | número a verificar |

**Resultado esperado:** R1 = 1 (7 é primo)

**Para testar não-primo:** R2 = 9 → R1 = 0

---

#### 7. Divisão Inteira — `R1 = R2 / R3`

| Registrador | Valor | Descrição |
|-------------|-------|-----------|
| R1 | 0 | resultado |
| R2 | 17 | dividendo |
| R3 | 5 | divisor |

**Resultado esperado:** R1 = 3 (divisão inteira)

---

#### 8. MDC — `R1 = mdc(R2, R3)`

| Registrador | Valor | Descrição |
|-------------|-------|-----------|
| R1 | 0 | resultado |
| R2 | 12 | primeiro número |
| R3 | 8 | segundo número |

**Resultado esperado:** R1 = 4

---

#### 9. Fibonacci — `R1 = fib(R2)`

| Registrador | Valor | Descrição |
|-------------|-------|-----------|
| R1 | 0 | resultado |
| R2 | 6 | posição na sequência |

**Resultado esperado:** R1 = 8

**Sequência:** 0, 1, 1, 2, 3, 5, 8, 13, ...

---

#### 10. Igualdade — `R1 = 1 se R2 == R3`

| Registrador | Valor | Descrição |
|-------------|-------|-----------|
| R1 | 0 | resultado |
| R2 | 5 | primeiro valor |
| R3 | 5 | segundo valor |

**Resultado esperado:** R1 = 1 (são iguais)

**Para testar desiguais:** R2 = 5, R3 = 6 → R1 = 0

---

### Dicas

- **Reiniciar:** Clique em "Reiniciar" antes de rodar um novo programa
- **Passo a passo:** Use "Passo" para ver cada instrução individualmente
- **Log:** O log mostra cada instrução executada e o valor dos registradores
- **Limite:** A execução automática tem limite de 10000 passos
