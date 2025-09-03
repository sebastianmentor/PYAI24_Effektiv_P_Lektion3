class Bil:
    def __init__(self, märke:str):
        self.märke = märke

    @staticmethod
    def varva_motor():
        print("varvar motorn")

    @classmethod
    def fun_bil(cls):
        print(cls.__name__)


b = Bil("Volvo")
b.varva_motor()
b.fun_bil()