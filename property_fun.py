class Bil:
    def __init__(self, märke:str):
        self._märke = märke

    @property
    def märke(self):
        return self._märke
    

v = Bil("Volvo")

print(v.märke)
v.märke = "Saab"
print(v.märke)
