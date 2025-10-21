#!/usr/bin/env python3

## M3_Propag_algebriq.py
# (ÉLw = Éric.Lewin — ISTerre/OSUG/INSU.CNRS & DLST+PhITEM/UGA)
# v.1.0 '250821 : réalisation ;

import numpy as np
import matplotlib.pyplot as plt
import datetime
import lesOutilsCommuns as lOC

onPrinte = True  # not
onSauveFig =  True  # not


## Horodatage :
maintenant = str(datetime.datetime.now())
maintenant = (maintenant.split('.'))[0]
maintenant = maintenant.replace(':','').replace('-','').replace(' ','.')

## Authentification :
validation, prénom, code = lOC.validOper()


## Données "théoriques" :

rKRb = 720.0 ; sKRb = 7.2 / 2.
rRbSr = 0.720 ; sRbSr = 0.006 / 2.
rho_rKRb_rRbSr = -0.9

cRb = 2.0 ; sRb = 0.1 # [ppm]
rho_rKRb_cRb = -0.5
rho_rRbSr_cRb = 0.5

# vectoriel :
muRRC = np.array([rKRb, rRbSr, cRb])
sigRRC = np.array([sKRb, sRbSr, sRb])

# remplissage de la matrice 3×3 de corrélation de ces incertitudes :
rhoRRC = np.array([ [       1.       , rho_rKRb_rRbSr, rho_rKRb_cRb ], \
                    [ rho_rKRb_rRbSr,       1.      , rho_rRbSr_cRb], \
                    [  rho_rKRb_cRb , rho_rRbSr_cRb ,      1.      ] ])

# et les covariances d'incertitudes :
cov_rKRb_rRbSr = rho_rKRb_rRbSr *  sKRb * sRbSr
cov_rKRb_cRb   =  rho_rKRb_cRb  *  sKRb *  sRb
cov_rRbSr_cRb  =  rho_rRbSr_cRb * sRbSr *  sRb

covRRC = np.array([ [     sKRb**2   , cov_rKRb_rRbSr, cov_rKRb_cRb ], \
                    [ cov_rKRb_rRbSr,    sRbSr**2   , cov_rRbSr_cRb], \
                    [  cov_rKRb_cRb ,  cov_rRbSr_cRb,    sRb**2    ] ])

# Matriciellement :
matCovRRC  =  np.diag(sigRRC) @ rhoRRC @ np.diag(sigRRC)

## Contrôle des paramètres
if onPrinte :
   print()
   print(f"*** M3_Propag_algebriq.py pour {prénom} (vérif.{code}) : {maintenant} :")
   print()
   print("Paramètres mesurés (primaires) : moy ± 2.sigmas =")
   print(f"  K/Rb = {rKRb:.1f} ± {2.*sKRb:.1f}")
   print(f"  Rb/Sr = {rRbSr:.4f} ± {2.*sRbSr:.4f}")
   print(f"  cRb = {cRb:.2f} ± {2.*sRb:.2f}")
   print(" + matrice corrél.incert. :")
   print("( K/Rb Rb/Sr cRb )")
   print(np.round(rhoRRC,3))
   print("   ( rang de cette matrice =",np.linalg.matrix_rank(rhoRRC),")")
   # print(" + matrice covar.incert. :")
   # print("(   K/Rb       Rb/Sr      cRb )")
   # print(np.round(covRRC,5))
   print()
   epsilon = np.finfo(float).eps
   if np.any( np.abs(matCovRRC - covRRC) > 10. * epsilon ) :
      print(" ¡¡¡ Écart maxi entre les 2 façons de calculer \"matCovRRC\"")
      print("   supérieur à 10·epsilon !!!")
      print()


## Calcul et propagation algébrique d'incertitudes pour le troisième rapport :

rKSr = rKRb * rRbSr
sKSr = rKSr * np.sqrt( (sKRb/rKRb)**2 +(sRbSr/rRbSr)**2 + \
 		       2.*rho_rKRb_rRbSr*(sKRb/rKRb)*(sRbSr/rRbSr))

#__ rKRb = rKRb
#__ rKSr = rKRb * rRbSr
# avec la dérivation logarithmique :
cov_rKSr_rKRb = rKSr * rKRb  * ( (sKRb/rKRb)**2 + (cov_rKRb_rRbSr/rKRb/rRbSr) )
# ou encore avec la dérivation classique :
# cov_rKSr_rKRb = rRbSr * sKRb**2 + rKRb * cov_rKRb_rRbSr
# ce qui est bien la même chose, formellement.
rho_rKSr_rKRb = cov_rKSr_rKRb / sKSr / sKRb

#__ rRbSr = rRbSr
#__ rKSr = rKRb * rRbSr
# avec la dérivation logarithmique :
cov_rKSr_rRbSr = rKSr * rRbSr * ( (cov_rKRb_rRbSr/rKRb/rRbSr) + (sRbSr/rRbSr)**2 )
# ou encore avec la dérivation classique :
# cov_rKSr_rRbSr = rKRb * sRbSr**2 + rRbSr * cov_rKRb_rRbSr
# ce qui est bien la même chose, formellement.
rho_rKSr_rRbSr = cov_rKSr_rRbSr / sKSr / sRbSr
cov_rRbSr_rKRb = cov_rKRb_rRbSr


## Vecteurs et matrice juste sur les trois rapports :
muRaps = np.array([rKRb, rRbSr, rKSr])
sigRaps = np.array([sKRb, sRbSr, sKSr])
rhoRaps = np.array([ [        1.     , rho_rKRb_rRbSr, rho_rKSr_rKRb ], \
                  [ rho_rKRb_rRbSr,       1.      , rho_rKSr_rRbSr], \
                  [  rho_rKSr_rKRb  , rho_rKSr_rRbSr,      1.     ] ])

covRaps = np.array([ [    sKRb**2  , cov_rKRb_rRbSr, cov_rKSr_rKRb ], \
                  [ cov_rKRb_rRbSr,   sRbSr**2  , cov_rKSr_rRbSr], \
                  [  cov_rKSr_rKRb, cov_rKSr_rRbSr,   sKSr**2   ] ])

if onPrinte :
   print("Rapport calculé et propag.algébriq : moy ± 2.sigmas =")
   print(f"  ➥ K/Sr = {rKSr:.3f} ± {2.*sKSr:.3f}")
   print(" + matrice corrél.incert. entre les 3 rapports :")
   print("(  K/Rb   Rb/Sr  K/Sr )")
   print(np.round(rhoRaps,3))
   print("   ( rang de cette matrice =",np.linalg.matrix_rank(rhoRaps),")")
   print()

## Calculs et propagation algébrique d'incertitudes sur les concentrations

cK = rKRb * cRb # [ppm]
sK = cK * np.sqrt( (sKRb/rKRb)**2 + (sRb/cRb)**2 + \
 		   2.*rho_rKRb_cRb*(sKRb/rKRb)*(sRb/cRb) )

#__ cK = rKRb * cRb
#__ cRb = cRb
cov_cK_cRb = cK * cRb * ( rho_rKRb_cRb*(sKRb/rKRb)*(sRb/cRb) + (sRb/cRb)**2 )
# dérivation classique :
# cov_cK_cRb = rKRb * sRb**2 + cRb * cov_rKRb_cRb
rho_cK_cRb = cov_cK_cRb / sK / sRb

cSr = cRb / rRbSr # [ppm]
sSr = cSr * np.sqrt( (sRbSr/rRbSr)**2 + (sRb/cRb)**2 - \
 		     2.*rho_rRbSr_cRb*(sRbSr/rRbSr)*(sRb/cRb) )

#__ cSr = cRb / rRbSr
#__ cRb = cRb
cov_cSr_cRb = cSr * cRb * ( (sRb/cRb)**2 - rho_rRbSr_cRb*(sRbSr/rRbSr)*(sRb/cRb) )
# dérivation classique :
# cov_cSr_cRb = sRb**2 / rRbSr - cRb / rRbSr**2 * cov_rRbSr_cRb
rho_cSr_cRb = cov_cSr_cRb / sSr / sRb

#__ cSr = cRb / rRbSr
#__ cK = rKRb * cRb
cov_cSr_cK = cSr * cK * ( \
              rho_rKRb_cRb*(sKRb/rKRb)*(sRb/cRb) + (sRb/cRb)**2  \
               - rho_rRbSr_cRb*(sRb/cRb)*(sRbSr/rRbSr)  \
               - rho_rKRb_rRbSr*(sKRb/rKRb)*(sRbSr/rRbSr) )
# dérivation classique :
# cov_cSr_cK = cRb / rRbSr * cov_rKRb_cRb  + sRb**2 * rKRb / rRbSr  \
#                - cov_rKRb_rRbSr * cRb**2 / rRbSr**2  \
#                - cov_rRbSr_cRb * rKRb * cRb / rRbSr**2
rho_cSr_cK = cov_cSr_cK / sSr / sK


## Matriciellement :
muConcs = np.array([cRb, cK, cSr])
sigConcs = np.array([sRb, sK, sSr])

#     (     cRb    ,     cK    ,     cSr     )
rhoConcs = np.array([ \
      [     1.     , rho_cK_cRb, rho_cSr_cRb ], \
      [  rho_cK_cRb,      1.   ,  rho_cSr_cK ], \
      [ rho_cSr_cRb, rho_cSr_cK,      1.     ] ])
covConcs = np.array([ \
      [   sRb**2   , cov_cK_cRb, cov_cSr_cRb ], \
      [  cov_cK_cRb,    sK**2  ,  cov_cSr_cK ], \
      [ cov_cSr_cRb, cov_cSr_cK,    sSr**2   ] ])

if onPrinte :
   print("Concentrations calculées, et propag.algébriq : moy ± 2.sigmas =")
   print(f"  ➥ cK = ( {cK:.1f} ± {2.*sK:.1f} ) ppm")
   print(f"  ➥ cSr = ( {cSr:.3f} ± {2.*sSr:.3f} ) ppm")
   print(" + matrice corrél.incert. entre les 3 concentrations :")
   print("( cRb   cK    cSr )")
   print(np.round(rhoConcs,3))
   print("   ( rang de cette matrice =",np.linalg.matrix_rank(rhoConcs),")")
   print()


## La matrice complète de corrélations d'incertitudes :
# cov_rKRb_rRbSr = donnée par rho_rKRb_rRbSr

cov_rKRb_rKSr = cov_rKSr_rKRb # calculé plus haut
# cov_rKRb_cRb = donnée par rho_rKRb_cRb

#__ rKRb = rKRb
#__ cK = rKRb * cRb
cov_rKRb_cK = cRb * sKRb**2 + rKRb * cov_rKRb_cRb

#__ rKRb = rKRb
#__ cSr = cRb / rRbSr
cov_rKRb_cSr = cov_rKRb_cRb / rRbSr - cov_rKRb_rRbSr * cRb / rRbSr**2

cov_rRbSr_rKSr = cov_rKSr_rRbSr # calculé plus haut

# cov_rRbSr_cRb = donnée par rho_rRbSr_cRb

#__ rRbSr = rRbSr
#__ cK = rKRb * cRb
cov_rRbSr_cK = cov_rRbSr_rKRb * cRb + cov_rRbSr_cRb * rKRb

#__ rRbSr = rRbSr
#__ cSr = cRb / rRbSr
cov_rRbSr_cSr = - sRbSr**2 * cRb / rRbSr**2 + cov_rRbSr_cRb / rRbSr

#__ rKSr = rKRb * rRbSr
#__ cRb = cRb
cov_rKSr_cRb = cov_rKRb_cRb * rRbSr + cov_rRbSr_cRb * rKRb

#__ rKSr = rKRb * rRbSr
#__ cK = rKRb * cRb
cov_rKSr_cK = sKRb**2 * rRbSr * cRb  + cov_rKRb_cRb * rRbSr * rKRb + \
                cov_rRbSr_rKRb * rKRb * cRb  + cov_rRbSr_cRb * rKRb**2

#__ rKSr = rKRb * rRbSr
#__ cSr = cRb / rRbSr
cov_rKSr_cSr = cov_rKRb_cRb  - cov_rRbSr_rKRb * cRb / rRbSr  \
                 - sRbSr**2 * rKRb * cRb / rRbSr**2  \
                 + cov_rRbSr_cRb * rKRb / rRbSr

cov_cRb_cK = cov_cK_cRb  # calculé plus haut

cov_cRb_cSr = cov_cSr_cRb  # calculé plus haut

cov_cK_cSr = cov_cSr_cK  # calculé plus haut

#      K/Rb       Rb/Sr      K/Sr           cRb          cK           cSr
covAllParms = np.array([ \
  [ sKRb**2,cov_rKRb_rRbSr,cov_rKRb_rKSr,cov_rKRb_cRb,cov_rKRb_cK,cov_rKRb_cSr],
  [cov_rKRb_rRbSr,sRbSr**2,cov_rRbSr_rKSr,cov_rRbSr_cRb,cov_rRbSr_cK, \
                                                                 cov_rRbSr_cSr],
  [cov_rKRb_rKSr,cov_rRbSr_rKSr,sKSr**2,cov_rKSr_cRb,cov_rKSr_cK,cov_rKSr_cSr],
  [cov_rKRb_cRb,cov_rRbSr_cRb,cov_rKSr_cRb, sRb**2,  cov_cRb_cK, cov_cRb_cSr],
  [cov_rKRb_cK, cov_rRbSr_cK, cov_rKSr_cK, cov_cRb_cK,  sK**2,    cov_cK_cSr],
  [cov_rKRb_cSr,cov_rRbSr_cSr,cov_rKSr_cSr,cov_cRb_cSr,cov_cK_cSr,  sSr**2] ] )

# NB : on peut aussi créer cette matrice avec les blocs déjà calculés,
#   et en les complétant :
# on a déjà "covRaps", le bloc 3×3 "en haut à gauche",
#        et "covConcs", le bloc 3×3 "en bas à droite")
# il nous faut créer le bloc 3×3 "en haut à droite",
#   et son transposé "en bas à gauche".
bloc_haut_droite = np.array([ \
  [ cov_rKRb_cRb, cov_rKRb_cK,  cov_rKRb_cSr  ],
  [ cov_rRbSr_cRb,cov_rRbSr_cK, cov_rRbSr_cSr ],
  [ cov_rKSr_cRb, cov_rKSr_cK,  cov_rKSr_cSr  ] ])
covBlockParms = np.block([ \
   [     covRaps       , bloc_haut_droite ], \
   [ bloc_haut_droite.T,    covConcs      ] ])

if onPrinte :
   if np.any( np.abs(covBlockParms - covAllParms) > 10. * epsilon ) :
      print(" ¡¡¡ Écart maxi entre les 2 façons de calculer \"covAllParms\"")
      print("   supérieur à 10·epsilon !!!")
      print()


# Calcul de la matrice de corrélation des incertitudes 
#  à partir de la matrice de covariance :

invsigAllParms = np.diag(np.hstack([1./sigRaps,1./sigConcs]))

rhoAllParms = invsigAllParms @ covAllParms @ invsigAllParms

if onPrinte :
   print("Matrice corrél.incert. entre les 6 grandeurs géochimiques :")
   print("(  K/Rb   Rb/Sr  K/Sr   cRb    cK     cSr )")
   print(np.round(rhoAllParms,3))
   print("   ( rang de cette matrice =",np.linalg.matrix_rank(rhoAllParms),")")
   print()


## Approche intégralement matricielle :

Jacobienne = np.array( [ \
  # /rKRb ,     /rRbSr     ,   /cRb
  [   1.  ,       0.       ,     0.   ], # rKRb 
  [   0.  ,       1.       ,     0.   ], # rRbSr
  [ rRbSr ,      rKRb      ,     0.   ], # rKSr = rKRb * rRbSr
  [   0.  ,       0.       ,     1.   ], # cRb
  [  cRb  ,       0.       ,   rKRb   ], # cK = cRb * rKRb
  [   0.  , -cRb/(rRbSr**2), 1./rRbSr ] # cSr = cRb / rRbSr
] )


covAll6Parms = Jacobienne @ matCovRRC @ (Jacobienne.T)
sigAll6Parms = np.sqrt(np.diag(covAll6Parms))
invSigAll6Parms = 1. / sigAll6Parms
rhoAll6Parms = np.diag(invSigAll6Parms) @ covAll6Parms \
                                      @ np.diag(invSigAll6Parms)

# test si on veut pour forcer le test qui suit à "beuguer" :
# rhoAll6Parms[1,3] += 11.*epsilon

if onPrinte :
   if np.any( np.abs(rhoAll6Parms - rhoAllParms) > 10. * epsilon ) :
      print(" ¡¡¡ Écart maxi entre les 2 façons de calculer \"rhoAllParms\"")
      print("   supérieur à 10·epsilon !!!")
   else :
      print("NB : le calcul explicite des éléments de \"rhoAllParms\", et")
      print("  le calcul matriciel global convergent à mieux que 10·epsilon.")
   print()

print("##")
##