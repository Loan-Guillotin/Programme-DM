#!/usr/bin/env python3

## M2_Simul_lognormal.py
# (ÉLw = Éric.Lewin — ISTerre/OSUG/INSU.CNRS & DLST+PhITEM/UGA)
# v.1.0 '250820 : réalisation ;

import numpy as np
import matplotlib.pyplot as plt
import datetime
import lesOutilsCommuns as lOC

onPrinte = True  # not
onSauveFig = not True  # not

def sim_M2(i,printa,printb,printc):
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
    
    nbMesSim = 100
    
    
    # Vérif.
    
    rhoRRC = np.array([ [        1.     , rho_rKRb_rRbSr, rho_rKRb_cRb ], \
                        [ rho_rKRb_rRbSr,       1.      , rho_rRbSr_cRb], \
                        [ rho_rKRb_cRb  , rho_rRbSr_cRb ,      1.      ] ])
    
    
    ## Authentification et reproductibilité de l'aléatoire
    validation, prénom, code = lOC.validOper()
    np.random.seed(validation)
    
    
    ## Contrôle des paramètres
    if printa :
       print()
       print(f"*** M2_Simul_lognormal.py pour {prénom} (vérif.{code}) : {maintenant} :")
       print()
       print("Paramètres mesurés (primaires) : moy ± 2.sigmas =")
       print(f"  K/Rb = {rKRb:.1f} ± {2.*sKRb:.1f}")
       print(f"  Rb/Sr = {rRbSr:.4f} ± {2.*sRbSr:.4f}")
       print(f"  cRb = {cRb:.2f} ± {2.*sRb:.2f}")
       print(" + matrice corrél.incert. :")
       print(np.round(rhoRRC,3))
       print()
    
    
    ## Loi normale associée aux log-parms
    
    #rKRb = exp(mu1+sig1²/2)  =  exp(mu1) * sqrt(1+(sKRb/rKRb)²)
    #(sKRb/rKRb)² = exp(sig1²)-1
    
    vrbKRb2 = (sKRb/rKRb)**2
    sig1 = np.sqrt(np.log(1.+ vrbKRb2))
    mu1 = np.log(rKRb) - np.log(1.+ vrbKRb2) / 2.
    
    vrbRbSr2 = (sRbSr/rRbSr)**2
    sig2 = np.sqrt(np.log(1.+ vrbRbSr2))
    mu2 = np.log(rRbSr) - np.log(1.+ vrbRbSr2) / 2.
    
    vrbcRb2 = (sRb/cRb)**2
    sig3 = np.sqrt(np.log(1.+ vrbcRb2))
    mu3 = np.log(cRb) - np.log(1.+ vrbcRb2) / 2.
    
    muLnRRC = np.array([mu1, mu2, mu3])
    sigLnRRC = np.array([sig1, sig2, sig3])
    rhoLnRRC = rhoRRC
    
    covLnRRC = np.diag(sigLnRRC) @ rhoLnRRC @ np.diag(sigLnRRC)
    
    if printa :
       print("Log-Paramètres préparés pour simul : moy ± 2.sigmas =")
       print(f"  ln(K/Rb) = {mu1:.3f} ± {2.* sig1:.3f}")
       print(f"  ln(Rb/Sr) = {mu2:.4f} ± {2.* sig2:.4f}")
       print(f"  ln(cRb) = {mu3:.2f} ± {2.* sig3:.2f}")
       print(" + matrice covar.incert. :")
       print(np.round(covLnRRC,6))
       print()
    
    
    ## Utilisation du Monte-Carlo ___gaussien___ sur les log-paramètres :
    
    lesMesuresLnRRCs = np.random.multivariate_normal( muLnRRC, covLnRRC, nbMesSim )
    plt.pause(0.001*nbMesSim)
    rKRbs  = np.exp(lesMesuresLnRRCs[:,0])
    rRbSrs = np.exp(lesMesuresLnRRCs[:,1])
    cRbs   = np.exp(lesMesuresLnRRCs[:,2])
    
    
    # Stats de la simulation MC :
    moyRRCsim = np.mean(np.exp(lesMesuresLnRRCs), axis=0)
    sigRRCsim = np.std(np.exp(lesMesuresLnRRCs), axis=0)
    rhoRRCsim = np.corrcoef(np.exp(lesMesuresLnRRCs).T)
    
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
    
    ## Graphes du triplet primaire "RRC" :
    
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
    
    # plt.suptitle(f"Simulation MC log-normale sur K/Rb, Rb/Sr et [Rb]\n({nbMesSim} tirs)")
    
    # if onSauveFig :
    #    nomFichFig = f"M2_Simul_lognormal.py.fig.{maintenant}.pdf"
    #    plt.savefig(nomFichFig, bbox_inches="tight")
    #    if onPrinte :
    #       print("Graphe sauvé dans le répertoire courant,")
    #       print(f"  fichier \"{nomFichFig}\".")
    #       print()
    
    # plt.show()
    
    
    ## Calcul des trois autres paramètres
    rKSrs = rKRbs * rRbSrs
    cKs = rKRbs * cRbs
    cSrs = cRbs / rRbSrs
    
    MesuresPlusCalculs = np.column_stack((np.exp(lesMesuresLnRRCs),rKSrs,cKs,cSrs))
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
    
    print("##")
    ##