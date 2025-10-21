#!/usr/bin/env python3

## M1_Simulat_normal.py
# (ÉLw = Éric.Lewin — ISTerre/OSUG/INSU.CNRS & DLST+PhITEM/UGA)
# v.1.0 '250819 : réalisation ;

import numpy as np
import matplotlib.pyplot as plt
import datetime
import lesOutilsCommuns as lOC

onPrinte = True  # not
onSauveFig =  False  # not

def sim_M1(i,printa,printb,printc):
    # fichier = open(r"C:\Users\PC\Desktop\fac\Cours_2025_2026\Maths\DM1\ressources\data.txt.txt", "w")
    
    ## Horodatage :
    maintenant = str(datetime.datetime.now())
    maintenant = (maintenant.split('.'))[0]
    maintenant = maintenant.replace(':','').replace('-','').replace(' ','.')
    
    
    ## Données "théoriques" :
    
    rKRb = 720.0 ; sKRb = 3.6
    rRbSr = 0.720 ; sRbSr = 0.003
    rho_rKRb_rRbSr = -0.9
    
    cRb = 2.0 ; sRb = 0.1 # [ppm]
    rho_rKRb_cRb = -0.5
    rho_rRbSr_cRb = 0.5
    
    nbMesSim = i
    
    
    
    ## Préparation de la simulation :
    
    cov_rKRb_rRbSr = rho_rKRb_rRbSr * sKRb  * sRbSr
    cov_rKRb_cRb   = rho_rKRb_cRb   * sKRb  * sRb
    cov_rRbSr_cRb  = rho_rRbSr_cRb  * sRbSr * sRb
    
    muRRC = np.array([rKRb, rRbSr, cRb])
    sigRRC = np.array([sKRb, sRbSr, sRb])
    rhoRRC = np.array([ [        1.     , rho_rKRb_rRbSr, rho_rKRb_cRb ], \
                        [ rho_rKRb_rRbSr,       1.      , rho_rRbSr_cRb], \
                        [ rho_rKRb_cRb  , rho_rRbSr_cRb ,      1.      ] ])
    
    covRRC = np.array([ [    sKRb**2    , cov_rKRb_rRbSr, cov_rKRb_cRb ], \
                        [ cov_rKRb_rRbSr,   sRbSr**2    , cov_rRbSr_cRb], \
                        [ cov_rKRb_cRb  , cov_rRbSr_cRb ,    sRb**2    ] ])
    
    
    ## Authentification et reproductibilité de l'aléatoire
    validation, prénom, code = lOC.validOper()
    np.random.seed(validation)
    
    
    ## Contrôle des paramètres
    if printa :
        print()
        print(f"*** M1_Simulat_normal.py pour {prénom} (vérif.{code}) : {maintenant} :")
        print()
        print("Paramètres mesurés (primaires) : moy ± 2.sigmas =")
        print(f"  K/Rb = {rKRb:.1f} ± {2.*sKRb:.1f}")
        print(f"  Rb/Sr = {rRbSr:.4f} ± {2.*sRbSr:.4f}")
        print(f"  cRb = {cRb:.2f} ± {2.*sRb:.2f}")
        print(" + matrice corrél.incert. :")
        print(np.round(rhoRRC,3))
       
    
    ## Utilisation du Monte-Carlo ___gaussien___ :
    
    lesMesuresRRCs = np.random.multivariate_normal( muRRC, covRRC, nbMesSim )
    plt.pause(0.0001*nbMesSim)
    rKRbs  = lesMesuresRRCs[:,0]
    rRbSrs = lesMesuresRRCs[:,1]
    cRbs   = lesMesuresRRCs[:,2]
    
    # Stats de la simulation MC :
    moyRRCsim = np.mean(lesMesuresRRCs, axis=0)
    sigRRCsim = np.std(lesMesuresRRCs, axis=0)
    rhoRRCsim = np.corrcoef(lesMesuresRRCs.T)
    
    if printb :
         # print(f"Stats de la simul.MC ({nbMesSim} tirages) gaussienne RRC : moy ± 2.sigmas :")
         # print(f"  K/Rb = ( {moyRRCsim[0]:.1f} ± {2.*sigRRCsim[0]:.1f} )")
         # print(f"  Rb/Sr = ( {moyRRCsim[1]:.4f} ± {2.*sigRRCsim[1]:.4f} )")
         # print(f"  cRb = ( {moyRRCsim[2]:.2f} ± {2.*sigRRCsim[2]:.2f} ) ppm")
         # print(" + matrice corrél.incert. :")
         # print(" [ K/Rb   Rb/Sr  cRb  ]")
         # print(np.round(rhoRRCsim,3))
         # print()
         j = str(i)
         K = str(f"{2.*sigRRCsim[0]:.1f}")
         cK = str(f"{2.*sigRRCsim[1]:.4f}")
         cSr = str(f" {2.*sigRRCsim[2]:.2f}")
         ecrire = j + "," + K + "," + cK + "," + cSr +'\n'
         print(ecrire)
         return ecrire
        
        # print(f"K/Rb = {2.*sigRRCsim[0]:.1f}")
        # print(f"Rb/Sr = {2.*sigRRCsim[1]:.4f}")
        # print(f"cRb =  {2.*sigRRCsim[2]:.2f}")
       
    # ## Graphes du triplet primaire "RRC" :
    
    # fig, axs = plt.subplots(ncols=2, nrows=2, figsize=(7,6) )
    #     # sharex=True, sharey=True, \
    
    # plt.subplot(2,2,1)
    # plt.plot(cRbs, rKRbs, 'b.', ms=2)
    # plt.ylabel("K/Rb")
    # #plt.axis([7,7.5,0.5,0.9])
    
    # plt.subplot(2,2,2)
    # plt.plot(rRbSrs, rKRbs, 'b.', ms=2)
    # plt.xlabel("Rb/Sr")
    # #plt.axis([0.8,1.2,0.5,0.9])
    
    # plt.subplot(2,2,3)
    # plt.plot(cRbs, rRbSrs, 'b.', ms=2)
    # plt.xlabel("cRb")
    # plt.ylabel("Rb/Sr")
    # #plt.axis([7,7.5,0.8,1.2])
    
    # plt.subplot(2,2,4)
    # # plt.gca().set_visible(False)
    # plt.text(0.5, 0.5, f"simulation pour {prénom}\n(vérif.{code})", ha="center")
    # plt.xticks([])
    # plt.xticks([])
    
    # # plt.annotate(1., 0., f"simulation pour {prénom}\n(vérif.{code})", \
    # #    xycoords="figure points", ha="right")
    
    # plt.suptitle(f"Simulation MC gaussienne sur K/Rb, Rb/Sr et [Rb]\n({nbMesSim} tirs)")
    
    
    # if onSauveFig :
    #     nomFichFig = f"M1_Simulat_normal.py.fig.{maintenant}.pdf"
    #     plt.savefig(nomFichFig, bbox_inches="tight")
    #     if onPrinte :
    #       print("Graphe sauvé dans le répertoire courant,")
    #       print(f"  fichier \"{nomFichFig}\".")
    #       print()
    
    # plt.show()
    
    
    ## Calcul des trois autres paramètres
    rKSrs = rKRbs * rRbSrs
    cKs = rKRbs * cRbs
    cSrs = cRbs / rRbSrs
    
    MesuresPlusCalculs = np.column_stack((lesMesuresRRCs,rKSrs,cKs,cSrs))
    rhoTous6 = np.corrcoef(MesuresPlusCalculs.T)
    
    if printc :
         # print("Stats des trois autres paramètres : moy ± 2.sigmas :")
         # print(f" ➥ K/Sr = ( {np.mean(rKSrs):.1f} ± {2.*np.std(rKSrs):.1f} )")
         # print(f" ➥ cK = ( {np.mean(cKs):.0f} ± {2.*np.std(cKs):.0f} ) ppm")
         # print(f" ➥ cSr = ( {np.mean(cSrs):.2f} ± {2.*np.std(cSrs):.2f} ) ppm")
         # print(" + matrice corrél.incert. :")
         # print(" [ K/Rb   Rb/Sr  cRb    K/Sr   cK     cSr  ]")
         # print(np.round(rhoTous6,3))
         j = str(i)
         K = str(f"{2.*np.std(rKSrs):.1f}")
         cK = str(f"{2.*np.std(cKs):.0f}")
         cSr = str(f"{2.*np.std(cSrs):.2f}")
         cc = str(f"{np.mean(cSrs):.2f}")
         ecrire = j + "," + K + "," + cK + "," + cSr + "," + cc+ '\n'
         return ecrire

    

sim_M1(400, False, False, True)
# t = sim_M1(100, False, False, True)
# print("oui : ", t)
