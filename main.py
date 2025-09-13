import os

comandos = ["repita", "abra", "fechar"]

def repetir(msg):
    str(msg)
    print(f"[ASPY]: {msg}")

def abra(msg):
    msg = msg[0]
    os.system(f"start {msg}.exe")
    return(print("[ASPY]: abrido"))


inicializado = True
while inicializado == True:
    chat = input("[ASPY] lendo comandos: ")

    if(chat):
        palavras = chat.split()
        
        for comando in comandos:
            if comando in palavras:
                match comando:
                    case "repita":
                        palavras.remove(comando)
                        repetir(palavras)

                    case "abra":
                        palavras.remove(comando)
                        abra(palavras)

                    case "fechar":
                        print("[ASPY] Fechando...")
                        inicializado = False

            elif comando == "":
                print("comando nao encontrado")
 
