from time import sleep
import random
pc = ['pedra', 'papel', 'tesoura']
pc1 = random.choice(pc)

print('Escolha: \n[1] Pedra \n[2] Papel \n[3] Tesoura \n[0] Sair')
opcao = int(input('Sua escolha: '))

if opcao == 1:
    print('JOKENPO..')
    sleep(2)
    print('Voce escolheu pedra')
    print('O computador escolheu {}'.format(pc1))
    if pc1 == 'pedra':
        print('Empate')
    elif pc1 == 'papel':
        print('Derrota')
    else:
        print('Vitoria')
elif opcao == 2:
    print('JOKENPO..')
    sleep(2)
    print('Voce escolheu papel')
    print('O computador escolheu {}'.format(pc1))
    if pc1 == 'pedra':
        print('Vitoria')
    elif pc1 == 'papel':
        print('Empate')
    else:
        print('Derrota')
elif opcao == 3:
    print('JOKENPO..')
    sleep(2)
    print('Voce escolheu tesoura')
    print('O computador escolheu {}'.format(pc1))
    if pc1 == 'pedra':
        print('Derrota')
    elif pc1 == 'papel':
        print('Vitoria')
    else:
        print('Empate')
elif opcao == 0:
    print('Saindo do jogo...')
    sleep(3)
else:
    print('Opção inválida')
