palavras = ['Olá', 'Python', 'Juliano', 'Asimov Academy']
dict_caracteres = {
palavra.lower(): len(palavra.replace(' ', ''))
for palavra in palavras
}
print(dict_caracteres)
# output: {'olá': 3, 'python': 6, 'juliano': 7, 'asimov academy': 13}