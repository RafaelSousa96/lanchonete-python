from xml.dom.minidom import ProcessingInstruction

print('==== LANCHONETE PYTHON ====')

print('[1] - HAMBÚGUE (R$ 15)')
print('[2] - PIZZA (R$ 25)')
print('[3] - REFRIGERANTE (R$ 6)')
print('[4] - BATATA FRITA (R$ 10)')
print('\n')

opcao = int(input('Escolha o produto: '))
quantidade = int(input('Escolha a quantidade: '))
print('\n')

#Classificar Pedido
if quantidade >= 81:
    print('\033[31mPedido Grande\033[m')
elif quantidade >= 31:
    print('\033[32mPedido Médio\033[m')
elif quantidade >= 1:
    print('\033[33mPedido Pequeno\033[m')
else:
    print('Quantidade Invalida')


if quantidade <= 0:
    print('\033[0;31mNão foi selecionado a quantidade\033[m')
    preco = 0

#Definir os preço

if opcao == 1:
    produto = 'Hamburgue'
    preco = 15
elif opcao == 2:
    produto = 'Pizza'
    preco = 25
elif opcao == 3:
    produto = 'Refrigerante'
    preco = 6
elif opcao == 4:
    produto = 'Batata frita'
    preco = 10
else:
    print('Produto invalido')
    preco = 0

#Calcular total

total = preco * quantidade

# Descontos

if total >= 100:
    desconto = 0.20
elif total >= 50:
    desconto = 0.10
else:
    desconto = 0

valor_total = total - (total * desconto)

#Formas de pagamento
print('\n')
print('[1] - Dinheiro')
print('[2] - Cartão de Crédito/Débito')
print('[3] - PIX')

pagamento = int(input('Escolha a forma de pagamento: '))
if pagamento == 1:
    desconto_extra = 0.05
elif pagamento == 3:
    desconto_extra = 0.03
elif pagamento == 2:
    desconto_extra = 0
else:
    desconto_extra = 0

valor_desconto_extra = valor_total * desconto_extra
valor_final = valor_total - (valor_total * desconto_extra)


#Resultado
print('\n')
if preco != 0:
    print('\033[1;31;44m====== RESUMO DO PEDIDO ======\033[m')
    print('Pedido: {}'.format(produto))
    print('Total: R$ {:.2f}'.format(total))
    print('Desconto: {}%'.format(int(desconto*100)))
    print('Desconto de Pagamento: R${:.2f}'.format(valor_desconto_extra))
    print('Valor Final: R${:.2f}'.format(valor_total))

#Mensagem Final
validacao = preco != 0 and quantidade > 0
if validacao:
    print('\nObrigado pela preferência!')
    print('Volte sempre!')

