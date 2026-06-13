with open('selecao_2026.txt', 'r', encoding='utf-8') as arquivo:
    print("--- ATACANTES CONVOCADOS PARA A COPA 2026 ---")
    
    for linha in arquivo:
        # Se a linha estiver vazia, pula para a próxima para evitar erros
        if not linha.strip():
            continue
            
        dados = linha.strip().split(',')
        
        # O .strip() aqui é a mágica que remove espaços antes ou depois do texto
        nome = dados[0].strip()
        posicao = dados[1].strip()
        
        # Agora a comparação fica 100% segura
        if posicao == "Atacante":
            print(f"⚽ {nome}")
print("cbskjbckjscjkscdsjb")