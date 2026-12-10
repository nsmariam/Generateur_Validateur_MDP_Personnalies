TYPES_DISPONIBLES = {
	"1": "pin",
	"2": "classique",
}


def choisir_type():
	"""Demande à l'utilisateur le type de mot de passe qu'il souhaite.

	Affiche un menu et redemande tant que la réponse n'est pas valide.

	Returns:
		Le type choisi : "pin" ou "classique"
	"""
	print("=== PassForge ===")
	print("Quel type de mot de passe voulez-vous ?")
	print("  1. Code PIN")
	print("  2. Mot de passe classique")

	while True:
		choix = input("Votre choix : ").strip()
		if choix in TYPES_DISPONIBLES:
			return TYPES_DISPONIBLES[choix]
		print("Choix invalide, tapez 1 ou 2.")


if __name__ == "__main__":
	type_choisi = choisir_type()
	print(f"Vous avez choisi : {type_choisi}")
