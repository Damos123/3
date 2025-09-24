# ...existing code...

largura = int(input("digite a largura: "))
altura = int(input("digite a altura: "))

if largura <= 0 or altura <= 0:
	# nada a imprimir para dimensões não-positivas
	pass
else:
	for linha in range(altura):
		if linha == 0 or linha == altura - 1:
			# borda superior ou inferior: linha cheia
			print('#' * largura)
		else:
			if largura <= 1:
				# coluna estreita: apenas '#'
				print('#' * largura)
			else:
				# borda lateral com espaços no meio
				print('#' + ' ' * (largura - 2) + '#')

