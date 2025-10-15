# Peça ao usuário que digite uma linguagem de programação (Python, Java ou C#). Exiba uma breve descrição sobre o uso dessa linguagem, como “Python é muito usado em IA e análise de dados.”
linguagem = str(input("Insira a linguagem de programação desejada:"))
if linguagem == "python":
    print("é uma linguagem de programação interpretada, de alto nível, versátil e popular, usada em desenvolvimento web, ciência de dados," \
    " inteligência artificial e automação, graças à sua sintaxe clara, fácil de aprender e amigável para iniciantes")
if linguagem == "java":
    print("é uma linguagem de programação popular, orientada a objetos e multiplataforma, " \
    "criada para ser executada em diferentes sistemas operacionais através da Máquina Virtual Java (JVM)")
if linguagem == "C#":
    print("linguagem de programação orientada a objeto, moderna e multiplataforma")