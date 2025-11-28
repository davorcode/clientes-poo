class Cliente: 
    def __init__(self, usuario, email, CI, saldo):
        self.usuario = usuario 
        self.email = email
        self.CI = CI
        self.saldo = saldo 

    def __str__(self):
        return f"Cliente:\n( usuario = {self.usuario}, email = {self.email}, CI = {self.CI}, saldo = {self.saldo} )"
            
    def agregar_saldo(self, saldo):
        self.saldo += saldo
                
    def quitar_saldo(self, saldo):
        if saldo <= self.saldo:
            self.saldo -= saldo
        else:
            print("saldo insuficiente")

    def para_json(self):
        return {
            "usuario": self.usuario,
            "email": self.email,
            "CI": self.CI,
            "saldo": self.saldo
        }
    @staticmethod
    def desde_json(data):
        return Cliente(
            data ["usuario"],
            data ["email"], 
            data ["CI"],
            data ["saldo"]
        )

class Cliente_premium(Cliente): 
    def __str__(self):
       return ( 
           "Cliente PREMIUM:\n"
           f"( usuario = {self.usuario}, email = {self.email}, CI = {self.CI}, saldo = {self.saldo} )") 

    def agregar_saldo(self, saldo):
        bonificacion = saldo * 0.05
        super().agregar_saldo(saldo) 
        self.saldo += bonificacion
    
    def quitar_saldo(self, saldo):
        return super().quitar_saldo(saldo)
    


        
       
    


        


    
    
    
