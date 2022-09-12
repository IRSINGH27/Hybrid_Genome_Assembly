#!/bin/bash
source ~/miniconda3/etc/profile.d/conda.sh;
conda activate annotation_assembly;
quast -1 /home/aswin/irsingh/Rotation/rotation_1/Hybrid_Genome_Assembly/Results/Trimmed/sample_03/Hi_Seq_T1_sample_03_1P.fastq -2 /home/aswin/irsingh/Rotation/rotation_1/Hybrid_Genome_Assembly/Results/Trimmed/sample_03/Hi_Seq_T1_sample_03_2P.fastq -o /home/aswin/irsingh/Rotation/rotation_1/Hybrid_Genome_Assembly/Quality_Control/quast/sample_03 -t 28 --silent /home/aswin/irsingh/Rotation/rotation_1/Hybrid_Genome_Assembly/Results/Genome_Assembly/sample_03_Short_Reads_Assembly/assembly.fasta;
