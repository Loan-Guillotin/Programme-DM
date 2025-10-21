# -*- coding: utf-8 -*-
"""
Created on Sun Oct 19 11:23:03 2025

@author: PC
"""
def boucle_1 ():
    import M1_Simulat_normal_modif as M1
    a = False
    b = False
    c = True
    result = ""
    
    if c :
        fichier = open(r"C:\Users\PC\Desktop\fac\Cours_2025_2026\Maths\DM1\ressources\Prog_modif\data.txt", "w")
    if b :
        fichier = open(r"C:\Users\PC\Desktop\fac\Cours_2025_2026\Maths\DM1\ressources\Prog_modif\data2.txt", "w")
    
    
    for j in range(10, 20, 10):
        M1.sim_M1(j, a, b, c)
        result = M1.sim_M1(j, a, b, c)
        print(result)
        fichier.write(result)
        
def boucle_2 ():
    import M2_Simul_lognormal_modif as M2
    a = False
    b = True
    c = False
    result = ""
    
    if c :
        fichier = open(r"C:\Users\PC\Desktop\fac\Cours_2025_2026\Maths\DM1\ressources\Prog_modif\data_2.txt", "w")
    if b :
        fichier = open(r"C:\Users\PC\Desktop\fac\Cours_2025_2026\Maths\DM1\ressources\Prog_modif\data2_2.txt", "w")
    
    
    for j in range(10, 4010, 10):
        M2.sim_M2(j, a, b, c)
        result = M2.sim_M2(j, a, b, c)
        print(result)
        fichier.write(result)
    
boucle_2()