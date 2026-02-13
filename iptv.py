conteudo = """
#EXTM3U
COLE_AQUI_TODO_O_TEXTO_QUE_VOCE_ENVIOU
"""

with open("lista_brasil.m3u", "w", encoding="utf-8") as f:
    f.write(conteudo.strip())

print("Arquivo lista_brasil.m3u criado com sucesso!")