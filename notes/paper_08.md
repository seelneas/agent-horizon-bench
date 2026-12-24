## Paper 8 — Liu et al. (2023)
### Lost in the Middle: How Language Models Use Long Contexts

**Paper:** https://arxiv.org/abs/2307.03172

### 1. Task design

This paper investigates how language models use information presented in long input contexts.

The authors study tasks such as:
- Multi-document question answering.
- Key-value retrieval.
- Finding relevant information within long contexts.

The experiments examine how the position of relevant information affects model performance.

### 2. Main findings

The paper identifies a position-related performance pattern.

Models often perform better when relevant information appears near the beginning or end of the context.

Performance can decrease when the relevant information is placed in the middle.

This means that providing a model with more context does not guarantee that it will use all the information equally well.

The location of relevant information can influence retrieval performance.

### 3. What I will reuse

- Investigating the effect of long conversation histories.
- Testing whether important information becomes harder to retrieve as context grows.
- Controlling the position of relevant information.
- Comparing performance under different context arrangements.
- Studying whether context management improves long-horizon execution.

### 4. What I will change or extend

My project will investigate context compaction as one of the scaffolding interventions.

The agent may need to retain important information throughout a long sequence of Ledger operations.

I will investigate whether reorganizing or compacting the execution history helps preserve access to relevant information.

Potential experiments include:
- Keeping the complete execution history.
- Compacting the history every 10 operations.
- Preserving important account information and previous operation summaries.
- Comparing execution reliability before and after compaction.

I should distinguish context-position effects from self-conditioning.

**Context-position effect:** Important information becomes harder to retrieve because of where it appears in a long context.

**Self-conditioning:** Earlier incorrect information influences subsequent model behavior.

These are related but different possible causes of execution failure.

