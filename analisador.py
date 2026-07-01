#!/usr/bin/env python3
import os # Importa o módulo do sistema operacional

# ---Analisador de logs de CIBERSEGURANÇA ---

#1. iNDICAMOS O ARQUIVO QUE QUEREMOS ANALISAR

arquivo_log = os.getenv("ARQUIVO_LOG", "acessos.log")
print("=" * 60)
print("🛡️  SISTEMA DE DETECÇÃO DE INTRUSÃO AUTOMATIZADO 🛡️")
print("=" * 60)
print(f"Lendo o arquivo: {arquivo_log}...\n")

#2. Abrinmos o arquivo de forma segura para leitura ('r' de read)
#Bloco de proteção : Pithon

try:
    with open(arquivo_log, "r") as arquivo:
        #Lemos linha por linha do log
        for linha in arquivo:

            # 3. Se a linha contiver o código "404", é uma tentativa de invasão ou erro critico

            if "404" in linha:
                print(f"🚨 ALERTA DE SEGURANÇA: Tentativa de varredura suspeita detectada!")
                print(f"↳ Rastro: {linha.strip()}")
                print("-" * 60)


                # 4. Caso contrário, se contiver "200", é apenas um tráfego normal

             
            elif "200" in linha:
                print(f"🟢 Tráfego Normal: {linha.strip()}")
                print("-" * 60)


        # 4. O ESCUDO: "...se der o erro de Arquivo Não Encontrado, capture o erro aqui!"
except FileNotFoundError:
    print(f"❌ ERRO CRÍTICO DE OPERAÇÃO:")
    print(f"   O arquivo '{arquivo_log}' não existe ou foi movido da pasta atual.")
    print(f"   Por favor, verifique as configurações da sua variável de ambiente.")
    print("=" * 60)
               
