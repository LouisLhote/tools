# Replace BEAST Alignment Script

This script allows you to replace the DNA alignment in a BEAST XML file while keeping all other parameters (priors, operators, MCMC settings, etc.) exactly the same.

## Requirements

- Python 3
- BioPython (`pip install biopython`)

## Usage

```bash
python replace_beast_alignment.py <input_xml> <new_fasta> <output_xml>
```

### Parameters

- `input_xml`: Path to your existing BEAST XML file (e.g., `XMLs/Capri_FULL_mono_relax.xml`)
- `new_fasta`: Path to the new FASTA alignment file (e.g., `BEAST/CAPRIPOX/ALIGN/Capri_aln_trimmed.1.0.fa`)
- `output_xml`: Path where the new BEAST XML file will be written

### Example

```bash
python replace_beast_alignment.py \
  XMLs/Capri_FULL_mono_relax.xml \
  BEAST/CAPRIPOX/ALIGN/Capri_aln_trimmed.1.0.fa \
  XMLs/Capri_FULL_mono_relax_trimmed.xml
```

## What it does

1. Reads your existing BEAST XML file
2. Finds the `<alignment>` section
3. Reads the new FASTA alignment file
4. Replaces the alignment section with sequences from the new FASTA
5. Keeps all other parameters (taxon dates, priors, operators, MCMC settings, etc.) unchanged
6. Writes the new XML file

## Important Notes

- The new FASTA file must contain sequences with the **same taxon IDs** as in your original XML file
- The script will match sequences by taxon ID (the FASTA header/sequence name)
- All sequences in the new alignment will be converted to uppercase
- The script preserves the exact formatting and structure of the original XML

## Available Alignment Files

Based on your project structure, you have these alignment files available:

### CAPRIPOX alignments:
- `BEAST/CAPRIPOX/ALIGN/Capri_aln_trimmed.1.0.fa`
- `BEAST/CAPRIPOX/ALIGN/Capri_aln_trimmed0.9.fa`
- `BEAST/CAPRIPOX/ALIGN/CAPRI_aln.fa`
- `BEAST/CAPRIPOX/ALIGN/CAPRI.fa`

### SPPV alignments:
- `BEAST/SPPV/ALIGN/SPPV_aln_trimmed.1.0.fa`
- `BEAST/SPPV/ALIGN/SPPV_aln_trimmed0.9.fa`
- `BEAST/SPPV/ALIGN/SPPV_aln.fa`
- `BEAST/SPPV/ALIGN/SPPV.fa`


