#!/usr/bin/env python3
import sys
sys.path.append("/opt/ros/noetic/lib/python3/dist-packages/")
# import spatialmath as sm
import numpy as np
import ast

def main():
    # Exemple de paramètres pour le modèle de plante robotique
    input_string = "[0.5, 1.0, 1.5, 2.0]"  # Par exemple, les longueurs des segments du robot

    # Utilisation d'ast.literal_eval pour convertir la chaîne en liste
    try:
        parameters = ast.literal_eval(input_string)
    except (ValueError, SyntaxError) as e:
        print(f"Erreur lors de l'évaluation des paramètres : {e}")
        return

    # Convertir les paramètres en tableau numpy pour les calculs
    parameters_array = np.array(parameters)

    # Exemples de calculs sur le modèle de plante
    print("Paramètres du modèle :", parameters_array)
    print("Longueur totale du robot :", np.sum(parameters_array))
    print("Longueur moyenne des segments :", np.mean(parameters_array))

    # Vous pouvez ajouter ici des calculs ou des simulations supplémentaires pour votre modèle de plante robotique

if __name__ == "__main__":
    main()

