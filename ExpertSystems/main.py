#!/usr/bin/env python3
from experta import *


# Definieer een fact voor een persoon.
class Persoon(Fact):
    naam = Field(str, mandatory=True)
    geslacht = Field(str, mandatory=True)

class OuderVan(Fact):
    ouder = Field(str, mandatory=True)
    kind = Field(str, mandatory=True)


class BroerZus(Fact):
    persoon1 = Field(str, mandatory=True)
    persoon2 = Field(str, mandatory=True)

class NeefNicht(Fact):
    persoon1 = Field(str, mandatory=True)
    persoon2 = Field(str, mandatory=True)

# Het expertsysteem voor de stamboom.
class Stamboom(KnowledgeEngine):

    # Zoek een keten:
    # grootouder > ouder > kleinkind
    @Rule(
        OuderVan(ouder=MATCH.grootouder, kind=MATCH.ouder),
        OuderVan(ouder=MATCH.ouder, kind=MATCH.kleinkind),
        Persoon(naam=MATCH.grootouder, geslacht=MATCH.geslacht),
    )
    def grootouder(self, grootouder, kleinkind, geslacht):
        if geslacht == "man":
            relatie = "opa"
        elif geslacht == "vrouw":
            relatie = "oma"
        else:
            relatie = "grootouder"

        print(f"{grootouder} is de {relatie} van {kleinkind}.")

    # Zoek directe ouder-kindrelaties.
    @Rule(
        OuderVan(ouder=MATCH.ouder, kind=MATCH.kind),
        Persoon(naam=MATCH.ouder, geslacht=MATCH.geslacht),
    )
    def ouder(self, ouder, kind, geslacht):
        if geslacht == "man":
            relatie = "vader"
        elif geslacht == "vrouw":
            relatie = "moeder"
        else:
            relatie = "ouder"

        print(f"{ouder} is de {relatie} van {kind}.")

    # Twee personen zijn broer/zus wanneer zij minstens één ouder delen.
    # De TEST zorgt ervoor dat dezelfde combinatie maar één keer wordt gemaakt:
    # bijvoorbeeld Nico + Lisa, niet ook Lisa + Nico.
    @Rule(
        OuderVan(ouder=MATCH.dezelfde_ouder, kind=MATCH.persoon1),
        OuderVan(ouder=MATCH.dezelfde_ouder, kind=MATCH.persoon2),
        TEST(lambda persoon1, persoon2: persoon1 < persoon2),
    )
    def vind_broer_zus(self, persoon1, persoon2):
        self.declare(BroerZus(
            persoon1=persoon1,
            persoon2=persoon2,
        ))

    # Print de gevonden broer/zus-relatie.
    @Rule(
        BroerZus(persoon1=MATCH.persoon1, persoon2=MATCH.persoon2),
        Persoon(naam=MATCH.persoon1, geslacht=MATCH.geslacht1),
        Persoon(naam=MATCH.persoon2, geslacht=MATCH.geslacht2),
    )
    def print_broer_zus(self, persoon1, persoon2, geslacht1, geslacht2):
        if geslacht1 == "man":
            relatie1 = "broer"
        elif geslacht1 == "vrouw":
            relatie1 = "zus"
        else:
            relatie1 = "broer of zus"

        if geslacht2 == "man":
            relatie2 = "broer"
        elif geslacht2 == "vrouw":
            relatie2 = "zus"
        else:
            relatie2 = "broer of zus"

        print(
            f"{persoon1} is de {relatie1} van {persoon2}; "
            f"{persoon2} is de {relatie2} van {persoon1}."
        )

    @Rule(
        BroerZus(persoon1=MATCH.ouder1, persoon2=MATCH.ouder2),
        OuderVan(ouder=MATCH.ouder1, kind=MATCH.kind1),
        OuderVan(ouder=MATCH.ouder2, kind=MATCH.kind2),
    )
    def vind_neef_nicht(self, kind1, kind2):
        self.declare(NeefNicht(
            persoon1=kind1,
            persoon2=kind2,
        ))

    @Rule(
        NeefNicht(persoon1=MATCH.persoon1, persoon2=MATCH.persoon2),
        Persoon(naam=MATCH.persoon1, geslacht=MATCH.geslacht1),
        Persoon(naam=MATCH.persoon2, geslacht=MATCH.geslacht2),
    )
    def print_neef_nicht(self, persoon1, persoon2, geslacht1, geslacht2):
        if geslacht1 == "man":
            relatie1 = "neef"
        elif geslacht1 == "vrouw":
            relatie1 = "nicht"
        else:
            relatie1 = "neef/nicht"

        if geslacht2 == "man":
            relatie2 = "neef"
        elif geslacht2 == "vrouw":
            relatie2 = "nicht"
        else:
            relatie2 = "neef/nicht"

        print(
            f"{persoon1} is de {relatie1} van {persoon2}; "
            f"{persoon2} is de {relatie2} van {persoon1}."
        )


# Maak het systeem en wis eventuele oude feiten.
engine = Stamboom()
engine.reset()


# Voeg personen toe.
engine.declare(Persoon(naam="Pieter", geslacht="man"))
engine.declare(Persoon(naam="Anna", geslacht="vrouw"))
engine.declare(Persoon(naam="Henk", geslacht="man"))

engine.declare(Persoon(naam="Maarten", geslacht="man"))
engine.declare(Persoon(naam="Sanne", geslacht="vrouw"))
engine.declare(Persoon(naam="Eva", geslacht="vrouw"))
engine.declare(Persoon(naam="Nico", geslacht="man"))
engine.declare(Persoon(naam="Lisa", geslacht="vrouw"))

engine.declare(Persoon(naam="Monique", geslacht="vrouw"))
engine.declare(Persoon(naam="Willem", geslacht="man"))
engine.declare(Persoon(naam="Linda", geslacht="vrouw"))
engine.declare(Persoon(naam="Femke", geslacht="vrouw"))
engine.declare(Persoon(naam="Saskia", geslacht="vrouw"))
engine.declare(Persoon(naam="Sophie", geslacht="onzijdig"))
engine.declare(Persoon(naam="Tom", geslacht="man"))
engine.declare(Persoon(naam="Daan", geslacht="man"))
engine.declare(Persoon(naam="Jeroen", geslacht="man"))
engine.declare(Persoon(naam="Bram", geslacht="man"))


engine.declare(Persoon(naam="Opa Piet", geslacht="man"))
engine.declare(Persoon(naam="Marga", geslacht="vrouw"))
engine.declare(Persoon(naam="Piet Senior", geslacht="man"))
engine.declare(Persoon(naam="Piet Junior", geslacht="man"))
engine.declare(Persoon(naam="Anja", geslacht="vrouw"))
engine.declare(Persoon(naam="Kim", geslacht="vrouw"))

engine.declare(Persoon(naam="Luuk", geslacht="man"))


# Ouders van Henk.
engine.declare(OuderVan(ouder="Pieter", kind="Henk"))
engine.declare(OuderVan(ouder="Anna", kind="Henk"))

# Ouders van Eva.
engine.declare(OuderVan(ouder="Maarten", kind="Eva"))
engine.declare(OuderVan(ouder="Sanne", kind="Eva"))

# Ouders van Monique.
engine.declare(OuderVan(ouder="Maarten", kind="Monique"))
engine.declare(OuderVan(ouder="Sanne", kind="Monique"))


# Ouders van Willem.
engine.declare(OuderVan(ouder="Maarten", kind="Willem"))
engine.declare(OuderVan(ouder="Sanne", kind="Willem"))

# Ouders van Linda.
engine.declare(OuderVan(ouder="Maarten", kind="Linda"))
engine.declare(OuderVan(ouder="Sanne", kind="Linda"))

# Ouders van Jeroen.
engine.declare(OuderVan(ouder="Maarten", kind="Jeroen"))
engine.declare(OuderVan(ouder="Sanne", kind="Jeroen"))

# Ouders van Daan.
engine.declare(OuderVan(ouder="Willem", kind="Daan"))

# Ouders van Tom.
engine.declare(OuderVan(ouder="Linda", kind="Tom"))


# De ouders van de kinderen van Linda en Bram.
engine.declare(OuderVan(ouder="Linda", kind="Femke"))
engine.declare(OuderVan(ouder="Bram", kind="Femke"))
engine.declare(OuderVan(ouder="Linda", kind="Sophie"))
engine.declare(OuderVan(ouder="Bram", kind="Sophie"))
engine.declare(OuderVan(ouder="Linda", kind="Saskia"))
engine.declare(OuderVan(ouder="Bram", kind="Saskia"))

# Ouders van Nico.
engine.declare(OuderVan(ouder="Henk", kind="Nico"))
engine.declare(OuderVan(ouder="Eva", kind="Nico"))

# Ouders van Lisa.
engine.declare(OuderVan(ouder="Henk", kind="Lisa"))
engine.declare(OuderVan(ouder="Eva", kind="Lisa"))

# Ouders van Piet Senior.
engine.declare(OuderVan(ouder="Opa Piet", kind="Piet Senior"))
engine.declare(OuderVan(ouder="Marga", kind="Piet Senior"))

# Ouders van Piet Junior.
engine.declare(OuderVan(ouder="Piet Senior", kind="Piet Junior"))
engine.declare(OuderVan(ouder="Anja", kind="Piet Junior"))

# Ouders van Kim.
engine.declare(OuderVan(ouder="Piet Senior", kind="Kim"))
engine.declare(OuderVan(ouder="Anja", kind="Kim"))

# Ouders van Luuk.
engine.declare(OuderVan(ouder="Nico", kind="Luuk"))
engine.declare(OuderVan(ouder="Kim", kind="Luuk"))

# Start het expertsysteem.
engine.run()