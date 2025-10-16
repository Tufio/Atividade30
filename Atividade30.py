# Peça ao usuário que digite uma linguagem de programação (Python, Java ou C#).
#  Exiba uma breve descrição sobre o uso dessa linguagem,
#  como “Python é muito usado em IA e análise de dados.”

print('Vamos aprender um pouco sobre programação')
print('Para continuar digete um dos seguintes codígos para mostrar um breve resumo sobre o uso destas linguagens de programação')
print(' Python: 1 , Java: 2, C#: 3')
codigo_usua= int(input("Digete o codígo:"))

python= 'Python é uma linguagem versátil e de fácil leitura, muito usada em ciência de dados, inteligência artificial, automação e desenvolvimento web.'
java= 'Java é conhecida por sua robustez e portabilidade, sendo amplamente utilizada em sistemas corporativos e aplicativos Android.'
c= 'C# é integrada ao ecossistema Microsoft, ideal para aplicações Windows, desenvolvimento web com ASP.NET e criação de jogos com Unity.'
if codigo_usua == 1:
    print(python)
elif codigo_usua == 2:
    print(java)
elif codigo_usua == 3:
    print(c)
else:
    print('Erro!')

