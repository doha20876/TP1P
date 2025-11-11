class Article:
    def __init__(self, reference: str, designation: str, prix_ht: float, stock: int):
        self.reference = reference
        self.designation = designation
        self.prix_ht = prix_ht
        self.stock = stock

    def valeur_stock(self) -> float:
        return self.prix_ht * self.stock

    def __str__(self):
        return f"Réf {self.reference} — {self.designation} : {self.stock} unités à {self.prix_ht} € HT"

    def approvisionner(self, qte: int):
        self.stock += qte
        with open("mouvements.log", "a", encoding="utf-8") as f:
            f.write(f"Approvisionnement {self.reference} +{qte}\n")


a1 = Article("A001", "Clavier", 25.5, 10)
a2 = Article("A002", "Souris", 12.9, 15)
a3 = Article("A003", "Écran", 180.0, 5)

articles = [a1, a2, a3]

for a in articles:
    print(a)

total = sum(a.valeur_stock() for a in articles)
print(f"Valeur d’inventaire : {total:.2f} €")
