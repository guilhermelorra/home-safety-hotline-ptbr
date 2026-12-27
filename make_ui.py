"""Writes pt/ui_1.txt. Long credit blocks only get their headings translated."""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
rows = {r["i"]: r["en"].replace("\r", "") for r in json.load(open(os.path.join(here, "en", "ui.json"), encoding="utf-8"))}

T = {
0: "[Pressione Qualquer Tecla]", 1: "ENVIAR", 2: "Comercial_\nde_TV.mv", 3: "Home Safety \nHotline",
4: "DIGITE O PIN AQUI", 5: "Dia 1", 6: "Zerar Progresso\nda Semana", 7: "Discord da NSE",
8: "Lista de Desejos\nna Steam", 9: "SAIR", 10: "Selecione abaixo um Pacote de Informações sobre Perigo Doméstico:",
11: "Créditos.txt", 12: "Opções", 13: "Temporário\nde Natal", 14: "X", 15: "USUÁRIO: VISITANTE #036", 16: "FECHAR",
17: "EM ESPERA", 18: "Assunto", 19: "Tamanho do Texto", 20: "Escopofobia (Medo de Ser Observado)",
21: "ENVIANDO AO CLIENTE...", 22: "Filtros de Fobia", 23: "Opção A", 24: "Sempre Mostrar Precisão",
26: "De", 27: "Resolução da Tela", 28: "NA LINHA: SUPERVISORA CAROL", 29: "Treino de\nLigações",
30: "Livro de Arte", 31: "v", 32: "Opções de Vídeo", 33: "Reprodutor de Vídeo", 34: "Fichas",
35: "Botão para Pular Espera da Ligação", 36: "Zerar o progresso da semana? Não afeta opções nem desbloqueios.\n<color=red>(Não pode ser desfeito)</color>",
37: "Confirmar", 38: "Imunidade a Alegria Crítica", 39: "Controle o volume dos sons que entrarão em seus ouvidos.",
40: "Entomofobia (Medo de Insetos)", 41: "Filtro CRT",
42: "Desativa fotos do jogo que possam disparar fobias. OBS.: Não afeta descrições, áudio nem vídeo.",
43: "Nome..............................................................................Resposta Correta",
44: "ENVIO DE PIN DE ATENDIMENTO HSH", 45: "Amostra de Áudio",
47: "Tripofobia (Medo de Buracos)", 48: "Home Safety (Padrão)", 49: "Imunidade a Demissão",
50: "Controle os ajustes ópticos do seu visor digital.", 51: "::: Fichas :::", 53: "::: Detalhes da Ficha :::",
54: "NOME DO MONSTRO", 55: "Fichas HSH.exe", 56: "Tema de Cores", 57: "CHAMADA RECEBIDA:\n(XXX) XXX-XXXX",
58: "Relatório Semanal", 59: "Apagar Save", 61: "Relatório\nSemanal", 62: "Aracnofobia (Medo de Aranhas)",
63: "ENVIAR DADOS", 64: "Cinofobia (Medo de Cães)", 65: "HSH: CHAMADA DE CLIENTE", 66: "Promoção em andamento. Aguarde.",
67: "CONECTANDO LIGAÇÃO...", 68: "Arquivo de Texto", 69: "Opções de Volume", 70: "NA LINHA: NOME DO CLIENTE",
71: "Volume dos Efeitos", 72: "Pico_do_\nTrovão.mv", 73: "Conteúdo", 74: "Transcrição:", 75: "Transmissão\n_8-4-95.mv",
76: "Correio", 77: "Título da Página", 78: "Claustrofobia (Medo de Lugares Apertados)", 79: "RESPOSTA",
80: "PROMOÇÃO EM ANDAMENTOOO", 81: "Volume Geral", 82: "Usar Fonte para Dislexia",
84: "Opções para manipulações pós-descida. Disponíveis após a promoção.", 85: "Assunto", 86: "Volume da Música",
87: "Mistérios_da\nCiência.mv", 88: " Tela Cheia", 89: "Nictofobia (Medo do Escuro)",
102: "CONECTANDO LIGAÇÃO", 103: "CONECTANDO LIGAÇÃO.", 104: "CONECTANDO LIGAÇÃO..",
105: "ENVIANDO AO CLIENTE", 106: "ENVIANDO AO CLIENTE.", 107: "ENVIANDO AO CLIENTE..",
108: "Opção B", 109: "Opção C", 110: "Bebedouro", 111: "Faz-Tudo", 112: "Céu Lunar", 113: "CHANCES:",
114: "+15 seg", 115: "ENVIAR RESPOSTA", 116: "Sair", 117: "INSTRUÇÕES", 118: "Bater Ponto", 119: "BATENDO O PONTO...",
120: "NÍVEL DE ALEGRIA: 100%", 121: "Bônus de Tempo", 122: "NA LINHA: GRACE", 123: "Encerrar Turno",
124: "Melhore a velocidade e a precisão dos seus Atendentes com o <b>Treino de Ligações!</b>\n\n<align=\"center\"> --- </align>\n\nAjude o máximo de <b>'CLIENTES'</b> que puder! Se <b><color=red>ERRAR 3 LIGAÇÕES</color></b>, você perde!\n\n<b>RESPOSTAS CERTAS </b>valem <b><color=red>50 pts</color></b> cada!\n\nMultiplique sua pontuação com <b>COMBOS</b>, acertando várias seguidas!",
125: "Tua Provação Começou", 126: "Fichas", 127: "<b><size=140%>Treino</size></b>\nde Ligações", 128: "Novo Recorde!",
129: "Ligações Atendidas", 130: "Recorde:", 131: "Maior Combo", 132: "PRECISÃO: 100%", 133: "Resultados",
134: "Iniciar", 135: "ENCERRANDO TURNO...", 136: "De Novo",
137: "<b>Seu Turno Acabou. </b>\n\nVocê chegou ao fim do expediente programado para hoje. Encerre o turno abaixo.",
138: "Ouvir Gravação", 139: "Detalhes da Ficha", 140: "TAXA DE PRECISÃO: 50%", 141: "Janela de Chamada",
142: "Pontuação Total", 143: "Atendimento HSH.exe",
144: "<b>Boas-vindas! </b>\n\nPara começar o turno, bata o ponto abaixo.", 145: "PRÓXIMA LIGAÇÃO", 146: "PAUSADO",
147: "ENVIAR PACOTE DE DADOS", 148: "Voltar ao Menu? <color=red>(O progresso será perdido)", 149: "Cancelar",
150: "Mostra Teu Saber", 151: "Segue Adiante", 152: "Persevera", 153: "Regozija-te", 154: "Expande Tua Mente",
155: "Liberta Tua Alma Contida", 156: "Descer", 157: "Alegria",
158: "BATENDO O PONTO", 159: "BATENDO O PONTO.", 160: "BATENDO O PONTO..",
161: "ENCERRANDO TURNO.", 162: "ENCERRANDO TURNO..", 163: "ENCERRANDO TURNO",
164: "Voltar ao\nMenu", 165: "USUÁRIO: REBECCA",
171: "Nome", 172: "OK", 173: "-1 | Nome do Monstro", 174: "<b>ERRO: </b> Ação proibida. Privilégios insuficientes.", 175: "Erro",
}

boot = [("MONITOR SETUP COMPLETE", "MONITOR CONFIGURADO"), ("FANS SETUP COMPLETE", "VENTOINHAS CONFIGURADAS"),
        ("SECURITY CHECK COMPLETE", "SEGURANÇA VERIFICADA"), ("UNDERSOIL CHECK COMPLETE", "SUBSOLO VERIFICADO"),
        ("HUMAN DNA CONFIRMED", "DNA HUMANO CONFIRMADO"), ("BOOTUP COMPLETE", "INICIALIZAÇÃO CONCLUÍDA"),
        ("OPENING OPERATING SYSTEM...", "ABRINDO SISTEMA OPERACIONAL...")]
login = [("LOGGING IN USER GUEST #036", "CONECTANDO VISITANTE #036"), ("LOGGING IN USER REBECCA", "CONECTANDO REBECCA")]
credits = [("<b>Programming, Writing, Art</b>", "<b>Programação, Roteiro, Arte</b>"), ("<b>Music & Sound</b>", "<b>Música e Som</b>"),
           ("<b>Casting/VA Director</b>", "<b>Elenco/Direção de Voz</b>"), ("<b>Cast</b>", "<b>Elenco</b>"),
           ("<b>Special Thanks To Our Patrons:</b>", "<b>Agradecimento Especial aos Apoiadores:</b>"),
           ("<b>Attributions</b>", "<b>Créditos de Terceiros</b>"), ("<b>Creative Director</b>", "<b>Direção Criativa</b>"),
           ("<b>Writing</b>", "<b>Roteiro</b>"), ("<b>Casting</b>", "<b>Escalação de Elenco</b>"),
           ("<b>VA Directors</b>", "<b>Direção de Voz</b>"), ("<b>Additional Entry Art</b>", "<b>Arte Adicional das Fichas</b>"),
           ("<b>Console Ports by Cerulean Games</b>", "<b>Versões de Console por Cerulean Games</b>")]

for i, en in rows.items():
    if i in T:
        continue
    table = boot if 90 <= i <= 96 else login if i in (98, 99, 100, 101, 167, 168, 169, 170) else credits if i in (25, 97, 166) else None
    if table is None:
        continue  # lorem ipsum placeholders stay as they are
    new = en
    for a, b in table:
        new = new.replace(a, b)
    assert new != en, i
    T[i] = new

left = [i for i in rows if i not in T]
print("untranslated:", [(i, rows[i][:25]) for i in left])
with open(os.path.join(here, "pt", "ui_1.txt"), "w", encoding="utf-8", newline="\n") as h:
    for i in sorted(T):
        h.write(f"@@ {i}\n{T[i]}\n")
