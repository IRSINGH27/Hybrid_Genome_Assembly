# Hybrid_Genome_Assembly
Short Project hybrid genome assembly and looking for selection in rice specific bacteria

This branch is working branch whose work will be pushed to main

```mermaid
graph TD
    Short[Short Reads] -->|FastaQC| B(Quality Control)
    Long[Long Reads] -->|NanoStat & NanoPlot| B
    B-->|Trimmomatic|Trim[Trimming]
    B-->|Porechoper|Trim
    Trim -.-> B
    Trim -->|Unicycler| Assm[Assembly]
    Assm-->|Prokka|GeneA[Genome Annotation]
    GeneA-.->|Quast|B
    GeneA-->GeneS[Gene Selection Study]
```
