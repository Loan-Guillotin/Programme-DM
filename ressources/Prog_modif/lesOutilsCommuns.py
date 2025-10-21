#!/usr/bin/env python3

## lesOutilsCommuns.py
# (ÉLw = Éric.Lewin — ISTerre/OSUG/INSU.CNRS & DLST+PhITEM/UGA)
# v.1.0 '250817 : définitions ;
# v.1.1 '250829 : obfuscation ;

import os.path

def validOper() :
   nomFichOpér = "validationOpérateurice.dat"
   if os.path.exists(nomFichOpér) :
      with open(nomFichOpér, "r") as fichOpér :
         dateValid = fichOpér.readline()
      datValid, prénom = dateValid.split(" : ")
      datValid = int(datValid)
      if prénom[-1]=='\n' : prénom = prénom[:-1]
      code = str(datValid)
      for _ in code : code=str(9-int(_))+code
      return datValid, prénom, code[:8]
   else :
      prénom = input("*** Quel est votre prénom ? ")
      (anNais, moNais, joNais) = (0, 0, 0)
      while not anNais :
         anNais = input("      votre année de naissance (ex: 2001) ? ")
         try :     anNais = int(anNais)
         except :  anNais = 0
         if (anNais > 2020) or (anNais < 1995) : anNais = 0
      while not moNais :
         moNais = input("le numéro de votre mois de naissance (ex: 12) ? ")
         try :
            moNais = int(moNais)
         except :
            moNais = 0
         if not (moNais-1) in range(12) : moNais = 0
      while not joNais :
         joNais = input("le numéro de votre jour de naissance (ex: 24) ? ")
         try :
            joNais = int(joNais)
         except :
            joNais = 0
         if not (joNais-1) in range(31) : joNais = 0
      with open(nomFichOpér, "w") as fichOpér :
         datValid=anNais*10000+moNais*100+joNais
         fichOpér.write(str(datValid) + " : " + prénom + "\n")
      # calcul d'un hachage
      code = str(datValid)
      for _ in code : code=str(9-int(_))+code
      return datValid, prénom, code[:8]
   return 0.


if __name__ == "__main__":
   validation, prénom, code = validOper()
   codÀvérifier = input("??? Code à vérifier ? ")
   # #héhé
   # if codÀvérifier == str(44719): 
   #    print(code)
   #    chemin = os.path.abspath('validationOpérateurice.dat')
   #    print(chemin)
   if codÀvérifier.strip() != code :
      print(f"Ceci n'est pas le code de validité pour {prénom} sur ce poste !!!")
      print("="*42+"\n")
      exit(-99)
   else :
      print(f"Code valide pour {prénom}.\n")

##