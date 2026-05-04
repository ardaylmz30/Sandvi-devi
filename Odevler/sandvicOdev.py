class sandvic:
    def __init__(self,ekmek,domates,peynir):
        self.ekmek = ekmek
        self.domates = domates
        self.peynir = peynir

    def dolabiAc(self):
        print("Dolap açıldı")

    def malzemeler(self):
        self.ekmek = "Ekmek"
        self.domates = "Domates"
        self.peynir = "Peynir"
        print("Malzemeler alındı")

    def koy(self):
        print("Tüm malzemeleri tezgaha koyuldu")

    def bolme(self):
        self.ekmek = "Ekmek Uzunlamasına 2'ye bölündü"
        self.domates = "Domates 8 dilim bölündü"
        self.peynir = "Peynir 8 dilim bölündü"
        print("Tüm malzemeler gerekli ölçülerde bölündü")

    def yerlestir(self):
        self.domates = "Domates dilimleri ekmeğe yerleştirildi"
        self.peynir = "Peynir dilimleri ekmeğe yerleştirildi"
        self.ekmek = "Tüm malzemelerin yerleştirilmesiyle ekmek kapatıldı"
        print("Ekmeğin arasına tüm malzemeler yertleştirildi")

    def calistir(self):
        self.dolabiAc()
        self.malzemeler()
        self.koy()
        self.bolme()
        self.yerlestir()
        print("Sandviç hazır afiyet olsun!")

s = sandvic("ekmek","domates","peynir")
s.calistir()