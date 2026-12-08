#BA = 15% 
#RS = 10%
#RJ = 5%
#GO = 8%

#CE = 12%
#

# um = Atribuição , == Comparação de valor, === Comparação estrita (Valor e Tipo)

#Entrada
#Temos dois tipos de variaveis , locais e globais
valor_compra = float(input("Digite o valor da compra: R$ ")) # global

estado = input("digite a sigla do estado: ").upper().strip() # strip() é igual ao trim() do java 

print(f"estado convertido para maiusculo = {estado}")

valor_frete = 0.0

if estado == 'BA' or estado == 'CE':
    valor_frete = valor_compra * 0.15 # local

elif estado == 'RS':
    valor_frete = valor_compra * 0.10

elif estado == 'RJ':
    valor_frete = valor_compra * 0.05

elif estado == 'GO':
    valor_frete = valor_compra * 0.08

print(f"valor do frete = R$ {valor_frete}")

valor_pagar = valor_compra + valor_frete

print(f"para o estado {estado} o valor total é R$ {valor_pagar}")