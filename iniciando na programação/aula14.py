a = 'AAA'
b = 'BBB'
c = 1.1

# formato = 'a= {0} b= {1} c= {2}'.format(a, b, c)

string = 'a= {} b= {} c= {}' # pode fazer: 'a= {} b= {} c= {:.2f}' 
formato = string.format(a, b, c)
# pode transformar em parametro nomeado tambem .format(a, b, nome2=c)
# tudo que vier depois do parametro nomeado tambem precisar ser nomeado

print(formato)