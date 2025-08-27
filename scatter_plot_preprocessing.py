# -*- coding: utf-8 -*-
"""
Created on Tue Aug 13 12:28:10 2024

@author: Egor Syroegin
"""
#takes two .out files after motif finder for ery and tel
#reduces files to build scatter plot by 1)
#exluding non-defined motifs and calculating stalling scores for both drugs
 
import os
import sys
#import sup_functions2 as sup
output_filename = 'text.csv'
output = []
ery_all_motifs_filename = sys.argv[1]
tel_all_motifs_filename = sys.argv[2]
counter = 1
nondefined_motifs = []
def motif_classifier(ery_ss, tel_ss, cutoff = 2):
    if ery_ss >= cutoff and tel_ss >= cutoff:
        return('both')
    if ery_ss >= cutoff and tel_ss < cutoff:
        return('ery_only')
    if ery_ss < cutoff and tel_ss >= cutoff:
        return('tel_only')
    if ery_ss < cutoff and tel_ss < cutoff:
        return('none')
        
#output_filename = sys.argv[3]
with open(ery_all_motifs_filename, 'r') as ery_inp:
    ery_stallings = ery_inp.readlines()
with open(tel_all_motifs_filename, 'r') as tel_inp:
    tel_stallings = tel_inp.readlines()

if len(ery_stallings) != len(tel_stallings):
    print('UNEQUAL AMOUNT OF STRINGS IN THE FILES')
else:
    for i in range (1, len(ery_stallings)):
        #ery
        ery_line_split = ery_stallings[i].split(',')
        nodrug_psite_ery = float(ery_line_split[8])
        ery_psite = float(ery_line_split[9])
        total_mrna_reads_nodrug = float(ery_line_split[10])
        total_mrna_reads_ery = float(ery_line_split[11])
        #tel
        tel_line_split = tel_stallings[i].split(',')
        nodrug_psite_tel = float(tel_line_split[8])
        tel_psite = float(tel_line_split[9])
        total_mrna_reads_tel = float(tel_line_split[11])
        if nodrug_psite_ery != nodrug_psite_tel:
            ('Warning Warning')
        if nodrug_psite_ery == 0 or tel_psite == 0 or ery_psite == 0:
            nondefined_motifs.append(ery_line_split + tel_line_split[8:])
        else:
            ery_ss = ery_psite/nodrug_psite_ery
            tel_ss = tel_psite/nodrug_psite_tel
            category = motif_classifier(ery_ss, tel_ss)
            out_string = ery_line_split[4] + ',' + ery_line_split[6] + ',' + str(ery_ss) + ',' + str(tel_ss) +\
                ','+str(total_mrna_reads_nodrug)+','+str(total_mrna_reads_ery)+','+str(total_mrna_reads_tel)+','+category+'\n'
            print(out_string)
            output.append(out_string)
print(len(output))
with open (output_filename, 'w') as out:
    out.write('name,sequence,ery_ss,tel_ss,total_mrna_reads_nodrug,mrna_reads_ery,mrna_reads_tel,category\n')
    for s in output:
        out.write(s)
#print(nondefined_motifs)        
