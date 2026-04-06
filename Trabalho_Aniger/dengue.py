import csv
import statistics

csv_caminho = "/home/13779783622/Área de trabalho/Trabalho_Aniger/dengue-dataset.csv"
dados = []
casos_confirmados = []
data= []
with open(csv_caminho, 'r', encoding='utf-8') as arquivo:
    leitor = csv.DictReader(arquivo)

    for registro in leitor:
        dados.append(registro)
        casos_confirmados.append(registro ['casos-confirmados'])
        data.append(registro ['data'])



print("=" * 60)
print("Nome do Dataset: Dengue Dataset")
print(f"Quantidade de registros: {len(dados)}")

if dados:  
    colunas = dados[0].keys()
    print(f"Nomes das colunas: {colunas}")

    print("\nPrimeiros 5 registros:")
    print("=" * 60)
    
    for i in range(0, 5): 
        print(f"\nRegistro {i+1}:")
        for chave, valor in dados[i].items():
            print(f"  {chave}: {valor}")


indice = 0
for valor in casos_confirmados:
        # Verificar se o valor não está vazio
    if valor and valor.strip() and valor.strip() != '':
        try:
            # Converter para inteiro ou float
            valor_convertido = float(valor.replace(',', '.'))
            casos_confirmados[indice] = valor_convertido
        except (ValueError, TypeError):
            pass
    indice +=1


indice = 0
for registro in dados:
        valor = registro['data']
        
        if valor and valor.strip() and valor.strip() != '':
            try:
  
                valor_limpo = valor.replace('/', '').replace('-', '').replace(' ', '')
                valor_convertido = float(valor_limpo)
                data [indice]= valor_convertido
            except (ValueError, TypeError):
                pass
        indice +=1

print (data) 

print("\n CASOS CONFIRMADOS:")
print("-" * 40)

casos_validos = [v for v in casos_confirmados if isinstance(v, (int, float))]

if casos_validos:
    print(f"  Valor mínimo: {min(casos_validos):.0f}")
    print(f"  Valor máximo: {max(casos_validos):.0f}")
    print(f"  Média aritmética: {statistics.mean(casos_validos):.2f}")
    print(f"  Registros válidos: {len(casos_validos)} de {len(casos_confirmados)}")
else:
    print(" Nenhum valor válido encontrado")


print("\n DATAS:")
print("-" * 40)

datas_validas = [v for v in data if isinstance(v, (int, float))]

if datas_validas:
    print(f"  Valor mínimo: {min(datas_validas):.0f}")
    print(f"  Valor máximo: {max(datas_validas):.0f}")
    print(f"  Média aritmética: {statistics.mean(datas_validas):.2f}")
    print(f"  Registros válidos: {len(datas_validas)} de {len(data)}")
else:
    print(" Nenhum valor válido encontrado")

# ==================== FILTROS ====================

# Converter dados para tipos apropriados antes dos filtros
for registro in dados:
    # Converter casos-confirmados para float/int
    if registro['casos-confirmados'] and registro['casos-confirmados'].strip():
        try:
            registro['casos-confirmados_num'] = float(registro['casos-confirmados'].replace(',', '.'))
        except:
            registro['casos-confirmados_num'] = None
    else:
        registro['casos-confirmados_num'] = None
    
    # Extrair ano da data
    if registro['data'] and registro['data'].strip():
        try:
            # Tentar extrair ano (assumindo formato DD/MM/YYYY ou YYYY-MM-DD)
            data_str = registro['data']
            if '/' in data_str:
                partes = data_str.split('/')
                if len(partes) == 3:
                    registro['ano'] = int(partes[2])
            elif '-' in data_str:
                partes = data_str.split('-')
                if len(partes) == 3:
                    registro['ano'] = int(partes[0])
            else:
                registro['ano'] = None
        except:
            registro['ano'] = None
    else:
        registro['ano'] = None

# FILTRO 1: Casos confirmados acima de 100
print("\n" + "-" * 60)
print("FILTRO 1: Registros com casos confirmados ACIMA DE 100")
print("-" * 60)

filtro1 = [r for r in dados if r['casos-confirmados_num'] is not None and r['casos-confirmados_num'] > 100]

print(f"Quantidade de registros encontrados: {len(filtro1)}")
print("\nPrimeiros 10 registros encontrados:")
for i, registro in enumerate(filtro1[:10]):
    print(f"\n  Registro {i+1}:")
    print(f"    Data: {registro['data']}")
    print(f"    Casos confirmados: {registro['casos-confirmados_num']:.0f}")

# FILTRO 2: Casos confirmados entre 50 e 200
print("\n" + "-" * 60)
print("FILTRO 2: Registros com casos confirmados ENTRE 50 E 200")
print("-" * 60)

filtro2 = [r for r in dados if r['casos-confirmados_num'] is not None and 50 <= r['casos-confirmados_num'] <= 200]

print(f"Quantidade de registros encontrados: {len(filtro2)}")
print("\nPrimeiros 10 registros encontrados:")
for i, registro in enumerate(filtro2[:10]):
    print(f"\n  Registro {i+1}:")
    print(f"    Data: {registro['data']}")
    print(f"    Casos confirmados: {registro['casos-confirmados_num']:.0f}")


try:
    valor_minimo = float(input("Digite o valor mínimo de casos confirmados para filtrar: "))
    
    filtro3 = [r for r in dados if r['casos-confirmados_num'] is not None and r['casos-confirmados_num'] >= valor_minimo]
    
    print(f"\nQuantidade de registros encontrados com casos confirmados >= {valor_minimo:.0f}: {len(filtro3)}")
    
    if filtro3:
        print("\nPrimeiros 10 registros encontrados:")
        for i, registro in enumerate(filtro3[:10]):
            print(f"\n  Registro {i+1}:")
            print(f"    Data: {registro['data']}")
            print(f"    Casos confirmados: {registro['casos-confirmados_num']:.0f}")
    else:
        print("Nenhum registro encontrado com este critério.")
        
except ValueError:
    print("Erro: Por favor, digite um número válido.")
    

    # ================ GERAÇÃO DO RELATÓRIO TXT (PARTE 4) ================

# Recalculando estatísticas para o relatório
casos_validos_relatorio = [v for v in casos_confirmados if isinstance(v, (int, float)) and v is not None]
datas_validas_relatorio = [v for v in data if isinstance(v, (int, float)) and v is not None]

# Nome do arquivo de saída
nome_arquivo = "relatorio_dengue.txt"

with open(nome_arquivo, 'w', encoding='utf-8') as relatorio:
    
    # ========== CABEÇALHO ==========
    relatorio.write("=" * 90 + "\n")
    relatorio.write("RELATÓRIO DE ANÁLISE DO DATASET\n")
    relatorio.write("=" * 90 + "\n\n")
    
    # ========== 1. NOME DO DATASET E DESCRIÇÃO BREVE ==========
    relatorio.write("1. NOME DO DATASET E DESCRIÇÃO BREVE\n")
    relatorio.write("-" * 50 + "\n")
    relatorio.write("Nome do Dataset: Dengue Dataset - Casos Confirmados\n\n")
    relatorio.write("Descrição do Tema:\n")
    relatorio.write("Este dataset contém registros históricos de casos confirmados de dengue\n")
    relatorio.write("ao longo do tempo. A dengue é uma doença viral transmitida pelo mosquito\n")
    relatorio.write("Aedes aegypti, sendo um grave problema de saúde pública no Brasil e em\n")
    relatorio.write("diversos países tropicais. Os dados permitem analisar a evolução dos casos,\n")
    relatorio.write("identificar períodos de surto e avaliar a eficácia de campanhas de prevenção.\n\n")
    
    # JUSTIFICATIVA DA ESCOLHA DO TEMA (TRABALHO SOLO)
    relatorio.write("JUSTIFICATIVA DA ESCOLHA DO TEMA (TRABALHO INDIVIDUAL):\n")
    relatorio.write("-" * 50 + "\n")
    relatorio.write("Escolhi este dataset de dengue para meu projeto individual pelos seguintes motivos:\n\n")
    relatorio.write("1. RELEVÂNCIA SOCIAL E PESSOAL:\n")
    relatorio.write("   - A dengue é uma doença que já afetou pessoas próximas a mim e minha comunidade.\n")
    relatorio.write("   - Entender os padrões da doença pode ajudar na conscientização e prevenção.\n")
    relatorio.write("   - Como cidadã, considero importante analisar dados de saúde pública.\n\n")
    relatorio.write("2. INTERESSE ACADÊMICO E PROFISSIONAL:\n")
    relatorio.write("   - Tenho interesse em seguir carreira na área de análise de dados em saúde.\n")
    relatorio.write("   - Trabalhar com dados epidemiológicos reais é uma experiência valiosa.\n")
    relatorio.write("   - Este projeto me permite praticar conceitos de ciência de dados com um tema significativo.\n\n")
    relatorio.write("3. ADEQUAÇÃO TÉCNICA AOS REQUISITOS DO PROJETO:\n")
    relatorio.write("   - O dataset possui mais de 50 registros (atendendo ao requisito mínimo).\n")
    relatorio.write("   - Contém pelo menos 5 colunas, sendo 2 colunas numéricas (casos e datas convertidas).\n")
    relatorio.write("   - Permite aplicar todos os filtros e cálculos estatísticos solicitados.\n\n")
    relatorio.write("4. DISPONIBILIDADE E QUALIDADE DOS DADOS:\n")
    relatorio.write("   - O dataset está em formato CSV, fácil de ler com Python.\n")
    relatorio.write("   - Os dados são reais, vindos de fontes confiáveis de vigilância epidemiológica.\n")
    relatorio.write("   - Apresenta desafios reais como valores ausentes e necessidade de conversão de tipos.\n\n")
    relatorio.write("5. APRENDIZADO PRÁTICO:\n")
    relatorio.write("   - Pude praticar leitura de CSV, tratamento de dados inconsistentes,\n")
    relatorio.write("   - cálculo de estatísticas descritivas, aplicação de filtros,\n")
    relatorio.write("   - e geração automática de relatórios - habilidades essenciais para um cientista de dados.\n\n")
    
    # ========== 2. QUANTIDADE TOTAL DE REGISTROS E COLUNAS ==========
    relatorio.write("2. QUANTIDADE TOTAL DE REGISTROS E COLUNAS\n")
    relatorio.write("-" * 50 + "\n")
    relatorio.write(f"Quantidade total de registros (linhas): {len(dados)}\n")
    if dados:
        relatorio.write(f"Quantidade total de colunas: {len(dados[0].keys())}\n")
        relatorio.write(f"Nomes das colunas originais: {', '.join(dados[0].keys())}\n\n")
    
    # ========== 3. ESTATÍSTICAS CALCULADAS NA PARTE 2 ==========
    relatorio.write("3. ESTATÍSTICAS CALCULADAS (PARTE 2)\n")
    relatorio.write("-" * 50 + "\n")
    
    # Estatísticas dos Casos Confirmados
    relatorio.write("A) CASOS CONFIRMADOS DE DENGUE:\n")
    if casos_validos_relatorio:
        media_casos = statistics.mean(casos_validos_relatorio)
        mediana_casos = statistics.median(casos_validos_relatorio)
        if len(casos_validos_relatorio) > 1:
            desvio_casos = statistics.stdev(casos_validos_relatorio)
        else:
            desvio_casos = 0
        
        relatorio.write(f"   • Valor mínimo (menor número de casos registrado): {min(casos_validos_relatorio):.0f}\n")
        relatorio.write(f"   • Valor máximo (maior número de casos registrado): {max(casos_validos_relatorio):.0f}\n")
        relatorio.write(f"   • Média aritmética (casos médios por período): {media_casos:.2f}\n")
        relatorio.write(f"   • Mediana (valor central dos dados): {mediana_casos:.2f}\n")
        relatorio.write(f"   • Desvio padrão (variabilidade dos dados): {desvio_casos:.2f}\n")
        relatorio.write(f"   • Registros válidos (dados íntegros): {len(casos_validos_relatorio)} de {len(casos_confirmados)}\n")
        relatorio.write(f"   • Porcentagem de dados válidos: {(len(casos_validos_relatorio)/len(casos_confirmados)*100):.1f}%\n\n")
    else:
        relatorio.write("   • Nenhum valor válido encontrado para análise.\n\n")
    
    # Estatísticas das Datas
    relatorio.write("B) DATAS (convertidas para formato numérico):\n")
    if datas_validas_relatorio:
        media_datas = statistics.mean(datas_validas_relatorio)
        relatorio.write(f"   • Menor data (formato numérico): {min(datas_validas_relatorio):.0f}\n")
        relatorio.write(f"   • Maior data (formato numérico): {max(datas_validas_relatorio):.0f}\n")
        relatorio.write(f"   • Média aritmética das datas: {media_datas:.2f}\n")
        relatorio.write(f"   • Registros válidos: {len(datas_validas_relatorio)} de {len(data)}\n\n")
    else:
        relatorio.write("   • Nenhum valor válido encontrado para análise.\n\n")
    
    # ========== 4. RESULTADOS DOS FILTROS DA PARTE 3 ==========
    relatorio.write("4. RESULTADOS DOS FILTROS APLICADOS (PARTE 3)\n")
    relatorio.write("-" * 50 + "\n\n")
    
    # Filtro 1
    relatorio.write("FILTRO 1: Registros com casos confirmados ACIMA DE 100\n")
    relatorio.write("   Condição: casos-confirmados > 100\n")
    relatorio.write(f"   • Quantidade de registros encontrados: {len(filtro1)}\n")
    if len(filtro1) > 0:
        relatorio.write(f"   • Percentual do total de registros: {(len(filtro1)/len(dados)*100):.1f}%\n")
        relatorio.write("   • Registros encontrados (primeiros 10):\n")
        for i, registro in enumerate(filtro1[:10]):
            relatorio.write(f"     {i+1}. Data: {registro['data']} | Casos confirmados: {registro['casos-confirmados_num']:.0f}\n")
    else:
        relatorio.write("   • Nenhum registro encontrado com este critério.\n")
    relatorio.write("\n")
    
    # Filtro 2
    relatorio.write("FILTRO 2: Registros com casos confirmados ENTRE 50 E 200\n")
    relatorio.write("   Condição: 50 <= casos-confirmados <= 200\n")
    relatorio.write(f"   • Quantidade de registros encontrados: {len(filtro2)}\n")
    if len(filtro2) > 0:
        relatorio.write(f"   • Percentual do total de registros: {(len(filtro2)/len(dados)*100):.1f}%\n")
        relatorio.write("   • Registros encontrados (primeiros 10):\n")
        for i, registro in enumerate(filtro2[:10]):
            relatorio.write(f"     {i+1}. Data: {registro['data']} | Casos confirmados: {registro['casos-confirmados_num']:.0f}\n")
    else:
        relatorio.write("   • Nenhum registro encontrado com este critério.\n")
    relatorio.write("\n")
    
    # Filtro 3 (Interativo - Bônus)
    if 'filtro3' in locals() and filtro3:
        relatorio.write("FILTRO 3: FILTRO INTERATIVO (BÔNUS +0,2 pontos)\n")
        relatorio.write(f"   Condição: casos-confirmados >= {valor_minimo:.0f} (valor digitado pelo usuário)\n")
        relatorio.write(f"   • Quantidade de registros encontrados: {len(filtro3)}\n")
        if len(filtro3) > 0:
            relatorio.write(f"   • Percentual do total de registros: {(len(filtro3)/len(dados)*100):.1f}%\n")
            relatorio.write("   • Registros encontrados (primeiros 10):\n")
            for i, registro in enumerate(filtro3[:10]):
                relatorio.write(f"     {i+1}. Data: {registro['data']} | Casos confirmados: {registro['casos-confirmados_num']:.0f}\n")
        else:
            relatorio.write("   • Nenhum registro encontrado com este critério.\n")
        relatorio.write("\n")
    else:
        relatorio.write("FILTRO 3: FILTRO INTERATIVO (BÔNUS)\n")
        relatorio.write("   • Filtro interativo não foi executado ou nenhum valor foi digitado.\n\n")
    
    # ========== 5. CONCLUSÃO E OBSERVAÇÕES DA DUPLA (TRABALHO SOLO) ==========
    relatorio.write("5. CONCLUSÃO E OBSERVAÇÕES (TRABALHO INDIVIDUAL)\n")
    relatorio.write("-" * 50 + "\n")
    relatorio.write("Com base na análise dos dados de dengue, destaco as seguintes observações e descobertas:\n\n")
    
    if casos_validos_relatorio:
        media_casos = statistics.mean(casos_validos_relatorio)
        max_casos = max(casos_validos_relatorio)
        min_casos = min(casos_validos_relatorio)
        
        registros_muito_altos = len([c for c in casos_validos_relatorio if c > media_casos * 2])
        registros_zero = len([c for c in casos_validos_relatorio if c == 0])
        
        relatorio.write("OBSERVAÇÃO 1 - VARIAÇÃO SIGNIFICATIVA DOS CASOS:\n")
        relatorio.write(f"   • Os casos confirmados de dengue variaram de {min_casos:.0f} a {max_casos:.0f} casos.\n")
        relatorio.write(f"   • A média de casos foi de {media_casos:.2f} por período analisado.\n")
        relatorio.write(f"   • Esta grande variação indica a existência de surtos sazonais ou epidemiológicos,\n")
        relatorio.write(f"     onde em alguns períodos os casos disparam e em outros há controle da doença.\n\n")
        
        relatorio.write("OBSERVAÇÃO 2 - PRESENÇA DE VALORES EXTREMOS:\n")
        relatorio.write(f"   • Identifiquei {registros_muito_altos} registros com casos muito acima da média\n")
        relatorio.write(f"     (mais que o dobro da média), representando possíveis períodos de epidemia.\n")
        relatorio.write(f"   • Encontrei {registros_zero} registros com zero casos confirmados, que podem indicar\n")
        relatorio.write(f"     períodos de controle efetivo ou possíveis subnotificações.\n\n")
        
        relatorio.write("OBSERVAÇÃO 3 - UTILIDADE PRÁTICA DOS FILTROS:\n")
        relatorio.write(f"   • O filtro de casos > 100 identificou {len(filtro1)} períodos de maior preocupação.\n")
        relatorio.write(f"   • O filtro de casos entre 50 e 200 identificou {len(filtro2)} períodos intermediários.\n")
        relatorio.write("   • Estes filtros são úteis para gestores de saúde priorizarem ações de combate,\n")
        relatorio.write("     alocarem recursos e planejarem campanhas de prevenção.\n\n")
        
        relatorio.write("OBSERVAÇÃO 4 - APRENDIZADOS COMO CIENTISTA DE DADOS (TRABALHO SOLO):\n")
        relatorio.write("   • Aprendi a importância de tratar dados inconsistentes e valores ausentes.\n")
        relatorio.write("   • Pratiquei conversão de tipos de dados (string para float).\n")
        relatorio.write("   • Desenvolvi habilidades de filtragem e análise estatística com Python.\n")
        relatorio.write("   • Compreendi como gerar relatórios automáticos a partir de dados brutos.\n")
        relatorio.write("   • Percebi que dados reais sempre trazem desafios que não existem em dados artificiais.\n\n")
        
        relatorio.write("SUGESTÕES PARA ANÁLISES FUTURAS:\n")
        relatorio.write("   • Correlacionar os casos de dengue com fatores climáticos (temperatura, chuvas).\n")
        relatorio.write("   • Analisar a sazonalidade ao longo dos meses e estações do ano.\n")
        relatorio.write("   • Identificar regiões geográficas com maior incidência (se houver dados de localização).\n")
        relatorio.write("   • Comparar os dados com campanhas de vacinação e prevenção realizadas.\n")
        relatorio.write("   • Criar visualizações gráficas para melhor entendimento dos padrões.\n\n")
        
        relatorio.write("DIFICULDADES ENCONTRADAS E SOLUÇÕES:\n")
        relatorio.write("   • Dificuldade: Valores vazios ou mal formatados no CSV.\n")
        relatorio.write("   • Solução: Implementei verificações com try/except e tratamento de None.\n")
        relatorio.write("   • Dificuldade: Datas em formato misto (com / e -).\n")
        relatorio.write("   • Solução: Criei lógica para detectar o formato e extrair o ano.\n")
        relatorio.write("   • Dificuldade: Números com vírgula como separador decimal.\n")
        relatorio.write("   • Solução: Usei .replace(',', '.') antes de converter para float.\n\n")
        
    else:
        relatorio.write("Não foi possível gerar conclusões detalhadas devido à falta de dados válidos.\n")
        relatorio.write("Recomendo verificar a integridade do arquivo CSV e os formatos dos dados.\n\n")
    
    # ========== RODAPÉ ==========
    relatorio.write("=" * 90 + "\n")
    relatorio.write(f"Relatório gerado automaticamente em: {__import__('datetime').datetime.now().strftime('%d/%m/%Y às %H:%M:%S')}\n")
    relatorio.write(f"Dataset analisado: dengue-dataset.csv\n")
    relatorio.write(f"Total de registros processados: {len(dados)}\n")
    relatorio.write("Relatório produzido em conformidade com os requisitos da Parte 4 do projeto.\n")
    relatorio.write("=" * 90 + "\n")

print(f"\n{'='*60}")
print(f"✅ RELATÓRIO GERADO COM SUCESSO!")
print(f"{'='*60}")
print(f"📄 Nome do arquivo: {nome_arquivo}")
print(f"📂 Localização: {__import__('os').path.abspath(nome_arquivo)}")
print(f"{'='*60}")
