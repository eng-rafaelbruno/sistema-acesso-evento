CONVIDADOS_VIP = ["Rafael Bruno", "Gabriel", "Sofia"]

def verificar_idade(idade: int) -> str:
    
    if idade >= 18:
        return "Entrada permitida. Bem-vindo ao evento!"
    
    return "Entrada negada. Este evento é apenas para maiores de idade."


def verificar_vip(nome: str) -> str | None:
    
    if nome.strip().title() in CONVIDADOS_VIP:
        return "Você é um(a) convidado(a) VIP! Aproveite o evento com acesso especial."
    
    return None


def main() -> None:
    
    print("Sistema de Acesso ao Evento")
    print("(Digite 'sair' a qualquer momento)\n")

    while True:
        entrada_idade = input("Qual é a sua idade? ").strip().lower()

        if entrada_idade == "sair":
            break

        try:
            idade = int(entrada_idade)
        except ValueError:
            print("Erro: Por favor, digite uma idade válida (número inteiro).")
            continue

        resultado_idade = verificar_idade(idade)
        print(f"-> {resultado_idade}")

        if idade >= 18:
            entrada_nome = input("Qual é o seu nome? ").strip()
            
            if entrada_nome.lower() == "sair":
                break

            status_vip = verificar_vip(entrada_nome)
            if status_vip:
                print(f" {status_vip}")
        
        print("-" * 30)


if __name__ == "__main__":
    main()