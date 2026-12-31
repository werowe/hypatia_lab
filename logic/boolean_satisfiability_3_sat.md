# Boolean Satisfiability and the 3-SAT Problem

## [New York Times Reference](https://www.nytimes.com/2026/12/31/science/ai-new-ideas-revisited.html)

After using an unusual method to solve a problem involving Boolean circuits — the logic that drives calculations inside a computer chip — OpenAI’s agents applied a similar trick to an elaborate algebra problem called “VP versus VNP.” Then they used much the same technique in conquering the Riemann hypothesis, long considered the most important unsolved problem in mathematics.


**Can you set the input switches so that the output LED turns on?**

That is the Boolean satisfiability problem, usually called **SAT**. The **3-SAT** version uses groups of up to three inputs, each of which can be inverted. Each group feeds an OR gate and is called a *clause*. An AND gate combines the outputs of all the clauses.

## Build the circuit in EveryCircuit

$$
Y = (A + B + C)(\overline{A} + \overline{B} + \overline{C})
$$

Here, $+$ means OR, a bar over a variable means NOT, and the two parentheses next to each other mean AND.

1. Connect switches $A$, $B$, and $C$ directly to a three-input OR gate.
2. Run each switch through its own NOT gate. Connect the three inverted signals to a second three-input OR gate.
3. Connect the outputs of both OR gates to an AND gate. Label its output $Y$.

In total, you need **three NOT gates, two OR gates, and one AND gate**.

## Try it yourself

Find one combination of inputs that makes $Y = 1$. Then use a truth table to find **how many** combinations work.

<details>
<summary>Check your answer</summary>

| A | B | C | First OR | Second OR | Y |
|---|---|---|---------:|----------:|--:|
| 0 | 0 | 0 | 0 | 1 | 0 |
| 0 | 0 | 1 | 1 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 |
| 0 | 1 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 1 | 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 |

**Six combinations work.** The first OR gate needs at least one switch set to 1. The second OR gate needs at least one switch set to 0 because its inputs are inverted. So the LED turns on whenever the switches include both a 0 and a 1.

</details>

## How big does the truth table get?

Each additional switch doubles the number of rows. With $n$ inputs, there are $2^n$ possible combinations.

| Inputs | Possible combinations |
|-------:|----------------------:|
| 3 | 8 |
| 8 | 256 |
| 16 | 65,536 |
| 32 | 4,294,967,296 |
| 64 | 18,446,744,073,709,551,616 |

## What did OpenAI discover?

The **Exponential Time Hypothesis (ETH)** said that, in the worst case, solving 3-SAT requires time that grows exponentially with the number of variables.

In October 2026, OpenAI reported a method that uses **tensor networks** to count all the input combinations that make the output 1 in *subexponential time*. The method represents the circuit as a network of small truth tables and combines them mathematically. It can count the solutions without testing every row of the full truth table one at a time.

If the count is greater than zero, we also have the answer to the original SAT question. At least one switch setting turns on the LED.

This result leaves **P versus NP** open. A subexponential algorithm can still take more time than any polynomial in the number of inputs.

## How does this relate to VP versus VNP?

When we simplify a Boolean expression, we try to use fewer gates. Circuit complexity asks how few gates **any** correct design could use as the number of inputs grows.

The **VP versus VNP** problem asks a related question about circuits that add and multiply. OpenAI's paper discusses how it adapted a technique from counting SAT solutions. The paper also cites OpenAI’s earlier work on the Exponential Time Hypothesis.

## Further reading

- [OpenAI's announcement about the Exponential Time Hypothesis](https://openai.com/index/building-scientific-understanding-with-academic-communities/)
- [OpenAI, *VP and VNP are different*, pages 3–4 (PDF)](https://wcook04.github.io/vp-vnp-reader/openai-2026-11-23/pdf/paper.pdf#page=3)
