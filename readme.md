# Intelligent Systems


## Opdracht Expert
Maak een voorbeeld systeem met (bijvoorbeeld!) je eigen "familieboom" als data en regels over vader, moeder, oom, neef/nicht (cousin en nephew) en laat het systeem vragen beantwoorden als "wie zijn (klein-)zonen".
Beschrijf/test de werking. Let op dat je geen feiten toevoegt die het systeem zelf af kan leiden dus hou de initiële kennisbank zo klein mogelijk.

Beschrijf ook hoe je dit systeem 'futureproof' maakt voor eenoudergezinnen, M/V/X genderneutraal of geslachtswijzigingen en huwelijk tussen personen van hetzelfde geslacht. Als een huwelijk tussen 3 personen ook al mag - kan het systeem dat aan?

Laat zien hoe/of het systeem Forward chaining en Backward chaining toepast en of nieuwe afgeleide feiten permanent of tijdelijk worden opgeslagen. Zoek ook of de gebruikte inference engine of expert system shell in gebruik is (geweest) in de praktijk en waar.

Maak een kort verslag van de aanpak, code en reflectie.

*maak boom*
*beandwoord vragen*
*Beschrijf futureproof maken*
*forward backward chaining*
*zijn er nieuwe en tijdelijke feiten opgeslagen*
*word deze inference engine/expert ook in praktijk gebruikt?*

### Test run

maak een virtueel enviroment met python 3.9 en instaleer:
```bash
python -m pip install --upgrade pip
python -m pip install experta
```
nu kun je main.py testen:
```bash
./main.py
```
zo worden nu allerlei fictieve relaties getoond.


## De opdracht Fuzzy

Maak een demo, rapport en presenteer de antwoorden op vragen zoals: Is het simpel te gebruiken? Is de code te begrijpen? Is het snel? Is de onderliggende code voor fuzzificatie en defuzzificatie, hedges en memberships goed te volgen? Is er een grafische output mogelijk? Is het veilig om in een robot te worden toegepast?

Schrijf het rapport in de vorm van een artikel dat in een computerblad kan worden gepubliceerd om anderen te informeren over de pro's en cons van het gekozen fuzzy logic raamwerk.

We willen liever met virtual enviroments werken, dus maken een venv
Installeer op Arch met:

```bash
python3 -m venv fuzzystuff
source fuzzystuff/bin/activate
pip install numpy scipy packaging matplotlib scikit-fuzzy networkx
```

Nu kunnen we fuzzy gebruiken.

test mijn fuzzy opdracht met:
```bash

```
Ik heb scikit getest met de volgende example

### Example:
Python3

import skfuzzy as fuzz
>>> import numpy as np
>>> x = np.arange(11)   
>>> mfx = fuzz.trimf(x, [0, 5, 10])
>>> x
array([ 0,  1,  2,  3,  4,  5,  6,  7,  8,  9, 10])
>>> mfx
array([0. , 0.2, 0.4, 0.6, 0.8, 1. , 0.8, 0.6, 0.4, 0.2, 0. ])


## Generic tricks to build to create 
 
```bash
python3.9 -m venv env
source env/bin/activate
```

eventueel updaten en instaleren in de enviromemnt doen we door:
```bash
python -m pip install --upgrade pip
python -m pip install experta ... hier kunnen meer pakketen
```

### to exit type:

```bash
deactivate
```


# Python different version

https://wiki.archlinux.org/title/Python#Other_versions

If you want to use a different Python version inside the virtual environment, you can use the -p/--python option of virtualenv:

```bash
$ virtualenv -p 3.8 envname
$ ls -l envname/bin/python
lrwxrwxrwx 1 foo foo 18 Jan 29 18:48 envname/bin/python -> /usr/bin/python3.8
```

# Py install pyknow

```bash
python3 -m pip install https://github.com/buguroo/pyknow/archive/refs/tags/v1.7.0.tar.gz
```

https://github.com/nilp0inter/experta/archive/refs/tags/v1.9.4.tar.gz

## Resources

## Gebruikte tools

https://pypi.org/project/fuzzylogic/
https://pypi.org/project/scikit-fuzzy/

scikit-fuzzy zou iets beter passen.

https://scikit-fuzzy.readthedocs.io/en/latest/userguide/getting_started.html


### VScode
https://code.visualstudio.com/docs/python/environments

### manual
https://www.clipsrules.net/documentation/v640/bpg640.pdf
