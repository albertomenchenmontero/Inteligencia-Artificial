"""
Created by Miguel Jimeno Casas in may 2024
Universidad Carlos III Madrid
"""

import matplotlib.pyplot as plt
from MFIS_Read_Functions import readRulesFile, readApplicationsFile, readFuzzySetsFile
import numpy as np
import skfuzzy as fuzz

def generate_results():

    # Lee las reglas desde un archivo
    rules = readRulesFile()
    # Lee las aplicaciones desde un archivo
    applications = readApplicationsFile()
    # Lee los conjuntos difusos de las variables de entrada desde un archivo
    fuzzySetsDictInputVarSet = readFuzzySetsFile('Files/InputVarSets.txt')
    # Lee los conjuntos difusos de los riesgos desde un archivo
    fuzzySetsDictRiskSet = readFuzzySetsFile('Files/Risks.txt')

    with open('Files/Results.txt', 'w') as resultsFile:
        # Para cada aplicación
        for app in applications:
            # Escribe el appId
            resultsFile.write(app.appId + "  ")
            # Calcula los valores de riesgo
            valores_de_riesgo = logica_borrosa(rules, fuzzySetsDictInputVarSet, app)
            # Escribe los valores de riesgo
            resultsFile.write(f"LowR: {round(valores_de_riesgo['Risk=LowR'], 2)}  MediumR: {round(valores_de_riesgo['Risk=MediumR'], 2)}  HighR: {round(valores_de_riesgo['Risk=HighR'], 2)}\n")
            #Calculamos el centroide
            centroide = calcular_centroide(valores_de_riesgo, fuzzySetsDictRiskSet)
            #Escribimos el centroide
            resultsFile.write(f"Centroide: {centroide}\n\n")

def logica_borrosa(RuleList, FuzzySetsDict, Application):
    # Inicializa los grados de membresía de los riesgos
    logica_borrosa_risk = {"Risk=LowR":0, "Risk=MediumR":0, "Risk=HighR":0}

    # Para cada regla
    for rule in RuleList:
        # Obtiene los antecedentes y consecuentes de la regla
        list_antec = rule.antecedent
        consec = rule.consequent

        # Inicializa el grado de membresía mínimo
        grado_de_memb_min = 1

        # Para cada antecedente
        for ant in list_antec:
            # Obtiene el conjunto difuso correspondiente al antecedente
            fuzzy = FuzzySetsDict[ant]

            # Busca el valor de la variable del antecedente en los datos de la aplicación
            for data in Application.data:
                if data[0] == fuzzy.var:
                    antc_val = data[1]
                    break

            # Calcula el grado de membresía del valor de la variable en el conjunto difuso
            grado_pertenencia = fuzz.interp_membership(fuzzy.x,fuzzy.y, antc_val)

            # Actualiza el grado de membresía mínimo
            grado_de_memb_min = grado_pertenencia if grado_pertenencia < grado_de_memb_min else grado_de_memb_min

        # Si el grado de membresía almacenado para el consecuente es menor que el grado de membresía mínimo, lo actualiza
        if logica_borrosa_risk[consec] < grado_de_memb_min:
            logica_borrosa_risk[consec] = grado_de_memb_min

    # Devuelve los grados de membresía de los riesgos
    return logica_borrosa_risk

def calcular_centroide(valores_de_riesgo, fuzzySetsDictRiskSet):

    #Primero se cargan los valores de los conjuntos difusos
    lowR = valores_de_riesgo['Risk=LowR']
    mediumR = valores_de_riesgo['Risk=MediumR']
    highR = valores_de_riesgo['Risk=HighR']

    #Se almacenan tambien los valores de los conjuntos difusos
    lowR_x = fuzzySetsDictRiskSet['Risk=LowR'].x
    lowR_y = fuzzySetsDictRiskSet['Risk=LowR'].y
    mediumR_y = fuzzySetsDictRiskSet['Risk=MediumR'].y
    highR_y = fuzzySetsDictRiskSet['Risk=HighR'].y

    #Se segmenta la informacion
    seg_lowR = np.minimum(lowR, lowR_y)
    seg_mediumR = np.minimum(mediumR, mediumR_y)
    seg_highR = np.minimum(highR, highR_y)


    #Se calcula el centroide
    centroide = fuzz.defuzz(lowR_x, np.maximum(seg_lowR, np.maximum(seg_mediumR,
                                                               seg_highR)), 'centroid')
    return centroide



def graphs():
    # Lee los conjuntos difusos
    fuzzySetsDict1 = readFuzzySetsFile('Files/InputVarSets.txt')
    fuzzySetsDict2 = readFuzzySetsFile('Files/Risks.txt')

    # Combina los dos diccionarios en uno
    fuzzySetsDict = {**fuzzySetsDict1, **fuzzySetsDict2}

    # Inicializa la lista de variables graficadas
    plotted_vars = []

    # Para cada conjunto difuso, genera una gráfica
    for setid, fuzzySet in fuzzySetsDict.items():
        # Si la variable no ha sido graficada, crea una nueva figura
        if fuzzySet.var not in plotted_vars:
            if plotted_vars:
                plt.xlabel(plotted_vars[-1])
                plt.ylabel('Membership Degree')
                plt.grid(True)
                plt.legend()
                plt.show()
            plt.figure()
            plotted_vars.append(fuzzySet.var)
        plt.plot(fuzzySet.x, fuzzySet.y, label=fuzzySet.label)

    # Muestra la última figura
    if plotted_vars:
        plt.xlabel(plotted_vars[-1])
        plt.ylabel('Membership Degree')
        plt.grid(True)
        plt.legend()
        plt.show()

generate_results()

graphs()