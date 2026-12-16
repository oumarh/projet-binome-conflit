def calculer_total(prix, quantite):
    prix_remise = prix * quantite * 0.90  # Remise 10% 
    return prix_remise * 1.18             # Puis TVA 18% 
print("Total :", calculer_total(1000, 2)) 