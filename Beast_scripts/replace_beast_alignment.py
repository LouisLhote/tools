#!/usr/bin/env python3
"""
Script to replace the alignment in a BEAST XML file while keeping all other parameters identical.

Usage:
    python replace_beast_alignment.py <input_xml> <new_fasta> <output_xml>

Example:
    python replace_beast_alignment.py XMLs/Capri_FULL_mono_relax.xml BEAST/CAPRIPOX/ALIGN/Capri_aln_trimmed.1.0.fa XMLs/Capri_FULL_mono_relax_new.xml
"""

import sys
import os
from Bio import SeqIO

def read_fasta_alignment(fasta_file):
    """Read a FASTA file and return sequences as a dictionary."""
    sequences = {}
    for record in SeqIO.parse(fasta_file, "fasta"):
        sequences[record.id] = str(record.seq).upper()
    return sequences

def replace_alignment_in_xml(xml_file, new_fasta_file, output_file):
    """
    Replace the alignment in a BEAST XML file with a new alignment from a FASTA file.
    
    Args:
        xml_file: Path to the input BEAST XML file
        new_fasta_file: Path to the new FASTA alignment file
        output_file: Path to the output BEAST XML file
    """
    print(f"Reading BEAST XML file: {xml_file}")
    
    # Read the entire XML file as text
    with open(xml_file, 'r', encoding='utf-8') as f:
        xml_content = f.read()
    
    # Find the alignment section
    alignment_start = xml_content.find('<alignment id="alignment"')
    if alignment_start == -1:
        print("ERROR: Could not find alignment element with id='alignment'")
        return False
    
    # Find the end of the alignment section
    # Look for the closing </alignment> tag
    alignment_end = xml_content.find('</alignment>', alignment_start)
    if alignment_end == -1:
        print("ERROR: Could not find closing </alignment> tag")
        return False
    
    alignment_end += len('</alignment>')
    
    print(f"Found alignment section (lines {xml_content[:alignment_start].count(chr(10)) + 1} to {xml_content[:alignment_end].count(chr(10)) + 1})")
    
    # Read the new FASTA file
    print(f"Reading new alignment from: {new_fasta_file}")
    try:
        sequences = read_fasta_alignment(new_fasta_file)
        print(f"Loaded {len(sequences)} sequences from FASTA file")
    except Exception as e:
        print(f"ERROR reading FASTA file: {e}")
        return False
    
    # Extract the alignment tag attributes
    alignment_tag_start = xml_content.find('<alignment', alignment_start)
    alignment_tag_end = xml_content.find('>', alignment_tag_start)
    alignment_tag = xml_content[alignment_tag_start:alignment_tag_end + 1]
    
    # Build the new alignment section
    print("Creating new alignment section...")
    new_alignment_lines = [alignment_tag]
    
    for taxon_id, sequence in sequences.items():
        # Format matches the original: <sequence>\n\t\t\t<taxon idref="TAXON_ID"/>\n\t\t\t\tSEQUENCE\n\t\t\t</sequence>
        seq_line = f'\t\t<sequence>\n\t\t\t<taxon idref="{taxon_id}"/>\n\t\t\t\t{sequence}\n\t\t\t</sequence>'
        new_alignment_lines.append(seq_line)
    
    new_alignment_lines.append('\t</alignment>')
    new_alignment = '\n'.join(new_alignment_lines)
    
    # Replace the old alignment with the new one
    new_xml_content = xml_content[:alignment_start] + new_alignment + xml_content[alignment_end:]
    
    print(f"Writing new BEAST XML file: {output_file}")
    
    # Write the modified XML
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(new_xml_content)
        print(f"Successfully created new BEAST XML file: {output_file}")
        print(f"  - Replaced alignment with {len(sequences)} sequences")
        print(f"  - All other parameters remain unchanged")
        return True
    except Exception as e:
        print(f"ERROR writing XML file: {e}")
        return False

def main():
    if len(sys.argv) != 4:
        print("Usage: python replace_beast_alignment.py <input_xml> <new_fasta> <output_xml>")
        print("\nExample:")
        print("  python replace_beast_alignment.py XMLs/Capri_FULL_mono_relax.xml \\")
        print("    BEAST/CAPRIPOX/ALIGN/Capri_aln_trimmed.1.0.fa \\")
        print("    XMLs/Capri_FULL_mono_relax_new.xml")
        sys.exit(1)
    
    xml_file = sys.argv[1]
    new_fasta_file = sys.argv[2]
    output_file = sys.argv[3]
    
    if not os.path.exists(xml_file):
        print(f"ERROR: XML file not found: {xml_file}")
        sys.exit(1)
    
    if not os.path.exists(new_fasta_file):
        print(f"ERROR: FASTA file not found: {new_fasta_file}")
        sys.exit(1)
    
    success = replace_alignment_in_xml(xml_file, new_fasta_file, output_file)
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()

