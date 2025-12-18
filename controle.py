class ControleRemoto:
    def __init__(self,cor,profundidade,largura):
        self.cor = cor
        self.profundidade = profundidade
        self.largura = largura

    def passar_canal(self,botao):
        if botao =='+':
            print('Aumentando o canal')
        elif botao =='-':
            print('Diminuindo o canal')

controle_remoto1=ControleRemoto('Preto','1 cm','5 cm')
controle_remoto2=ControleRemoto('Branco','1.5 cm','6 cm')

print(f'Controle Remoto 1: Cor: {controle_remoto1.cor}, Profundidade: {controle_remoto1.profundidade}, Largura: {controle_remoto1.largura}')
print(f'Controle Remoto 2: Cor: {controle_remoto2.cor}, Profundidade: {controle_remoto2.profundidade}, Largura: {controle_remoto2.largura}')

controle_remoto2.passar_canal('-')
controle_remoto1.passar_canal('+')