"""
CONSTANTE = 'Vareaveis' que não vão mudar
muitas condições no mesmo if (ruim)
    <- contagem de complexidade (ruim)
"""

velocidade = 60 # velocidade atual do carro 
local_carro = 90 # local em que o carro esta na estrada

RADAR_1 = 60 # velocidade maxima do radar 1 
LOCAL_1 = 100 # local onde o radar 1 esta
RADAR_RANGE = 1 # a distancia onde o radar pega

# if velocidade > RADAR_1:
#    print('o carro passou da velocidade maxima do radar')

# if local_carro >= (LOCAL_1 - RADAR_RANGE) and local_carro <= (LOCAL_1 + RADAR_RANGE) and velocidade > RADAR_1:
#   print('foi multado')

velocidade_carro_passou_radar_1 = velocidade > RADAR_1
carro_passou_radar_1 = local_carro >= (LOCAL_1 - RADAR_1) and local_carro <= (LOCAL_1 + RADAR_1)
carro_multado_radar_1 = carro_passou_radar_1 and velocidade_carro_passou_radar_1

if velocidade_carro_passou_radar_1:
    print('velocidade carro passou do radar 1')

if carro_passou_radar_1:
    print('carro passou o radar 1')

if carro_multado_radar_1:
    print('carro multado radar 1')