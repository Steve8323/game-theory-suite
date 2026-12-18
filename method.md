# How the results were made and checked

These are research preprints by Steven Hou, developed with substantial AI assistance in discovery, proof writing, programming, literature searches and internal review. A separate implementation can catch an indexing error. Two implementations can still share a false premise. These checks are internal, and the papers have not been independently peer reviewed.

## From an experiment to a theorem

1. Define the legal positions, whose turn it is, when play stops and which quantity a strategy guarantees. This can change a result. A fast Hex win and a short Hex path count different things.
2. Solve small games directly from their moves. Keep counterexamples to simpler guesses. Use symmetries only when they preserve the available replies and payoffs.
3. Look for a smaller description. In Building Nim it is enough to force one of four low bits to survive. In the tree game one can trade a star for a spider without changing who wins. In baccara banque the hidden deals sharing an observation have to be added before choosing a response.
4. Prove why the reduction is sufficient. On a finite board one can check a policy against every reply. For an infinite family the step that extends the certificate beyond the calculation needs its own argument. Read that argument before interpreting a replay.
5. Test the reduction by another route where possible. The Sim search uses symmetry and then checks the winning rules on labelled boards. The Hex pairing proof tests every choice of one cell per pair. Its negative result also uses two SAT engines with a common encoding. The Wythoff window calculation checks families without invoking the conditional deadline theorems.

## What the downloads contain

Each paper has its own directory. Start with paper.md for the mathematical argument and the stated rule convention. The source directory contains the programs, supporting proof notes and the data needed for the particular calculation. Some papers need only elementary counting. Their sample programs illustrate the proof on small boards. Others depend on an exhaustive computation. For those, the verifier is part of the evidence.

The release contains reproducible research materials for the selected results. It omits drafts and unrelated experiments. A recorded run is evidence of what was tested, and a fresh run is the way to check it on another machine. Short verification and full regeneration commands can differ. The articles explain the difference. Do not disable assertions.

## Selection and corrections

We compared the precise rules and statements against the references linked in each paper and searched for subsequent work. A previously conjectured formula is credited to its authors. The contribution can be the proof or a sharper bound. Previously solved games appear here only where a different result is being studied. The source search cannot rule out earlier work under other conventions, unpublished proofs or unindexed material. The collection makes no guarantee of first publication.

For a correction or an earlier source, please identify the paper, the position or theorem, and the exact convention used. The two recurring open questions are whether gap order holds for every fixed Wythoff list and how to produce a one-stone winning policy efficiently on every square Hex board.
