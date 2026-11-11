import io
from datetime import datetime

import streamlit as st
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_RIGHT
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer

# Configuração da página DEVE ser a primeira coisa
st.set_page_config(
    page_title="Gerador de Certificados",
    page_icon="📄",
    layout="centered"
)

# Mapeamento dos meses em português
meses_pt = {
    "January": "Janeiro",
    "February": "Fevereiro",
    "March": "Março",
    "April": "Abril",
    "May": "Maio",
    "June": "Junho",
    "July": "Julho",
    "August": "Agosto",
    "September": "Setembro",
    "October": "Outubro",
    "November": "Novembro",
    "December": "Dezembro"
}

# Função para formatar a data em português
def formatar_data_pt(data):
    if isinstance(data, str):
        data = datetime.strptime(data, "%d/%m/%Y")
    mes_ingles = data.strftime('%B')  # Nome do mês em inglês
    mes_portugues = meses_pt.get(mes_ingles, mes_ingles)  # Traduz para português
    return data.strftime(f'%d de {mes_portugues} de %Y')

# Conteúdos programáticos COMPLETOS
conteudos_programaticos = {
    "NR-01": [
        "Informações sobre as Condições e Meio Ambiente de Trabalho",
        "Introdução a Segurança no Trabalho",
        "Uso adequado dos Equipamentos de Proteção Individual - EPI",
        "Informações sobre os Equipamentos de Proteção Coletiva – EPC",
        "Acidente do trabalho",
        "Responsabilidades e Competências, e Riscos inerentes à sua função",
        "Certificado de Aprovação – CA",
        "Conservação, Higienização e Guarda dos EPI'S",
        "EPI para Proteção da Cabeça",
        "EPI para Proteção dos Olhos e Face",
        "EPI para Proteção Auditiva",
        "EPI para Proteção Respiratória",
        "EPI para Proteção do Tronco",
        "EPI para Proteção dos Membros Superiores e Membros Inferiores",
        "EPI para Proteção do Corpo Inteiro",
        "EPI para Proteção Contra Quedas com Diferença de Nível"
    ],
    "NR-06": [
        "Informações sobre as Condições e Meio Ambiente de Trabalho",
        "Introdução a Segurança no Trabalho",
        "Uso adequado dos Equipamentos de Proteção Individual - EPI",
        "Informações sobre os Equipamentos de Proteção Coletiva – EPC",
        "Acidente do trabalho",
        "Responsabilidades e Competências, e Riscos inerentes à sua função",
        "Certificado de Aprovação – CA",
        "Conservação, Higienização e Guarda dos EPI'S",
        "EPI para Proteção da Cabeça",
        "EPI para Proteção dos Olhos e Face",
        "EPI para Proteção Auditiva",
        "EPI para Proteção Respiratória",
        "EPI para Proteção do Tronco",
        "EPI para Proteção dos Membros Superiores e Membros Inferiores",
        "EPI para Proteção do Corpo Inteiro",
        "EPI para Proteção Contra Quedas com Diferença de Nível"
    ],
    "NR-01 e NR-06": [
        "Informações sobre as Condições e Meio Ambiente de Trabalho",
        "Introdução a Segurança no Trabalho",
        "Uso adequado dos Equipamentos de Proteção Individual - EPI",
        "Informações sobre os Equipamentos de Proteção Coletiva – EPC",
        "Acidente do trabalho",
        "Responsabilidades e Competências, e Riscos inerentes à sua função",
        "Certificado de Aprovação – CA",
        "Conservação, Higienização e Guarda dos EPI'S",
        "EPI para Proteção da Cabeça",
        "EPI para Proteção dos Olhos e Face",
        "EPI para Proteção Auditiva",
        "EPI para Proteção Respiratória",
        "EPI para Proteção do Tronco",
        "EPI para Proteção dos Membros Superiores e Membros Inferiores",
        "EPI para Proteção do Corpo Inteiro",
        "EPI para Proteção Contra Quedas com Diferença de Nível"
    ],
    "NR-35 (Trabalho em Altura)": [
        "Normas e regulamentos aplicáveis ao trabalho em altura",
        "Análise de Risco e condições impeditivas",
        "Riscos potenciais e medidas de prevenção e controle",
        "Sistemas, equipamentos e procedimentos de proteção coletiva",
        "Equipamentos de Proteção Individual para trabalho em altura: seleção, inspeção, conservação e limitação de uso",
        "Acidentes típicos em trabalhos em altura",
        "Equipamentos de guindar para elevação de pessoas e de materiais",
        "Noções de técnicas de resgate e primeiros socorros"
    ],
    "NR-33 (Trabalho em Espaço Confinado)": [
        "Definições e reconhecimento de espaços confinados",
        "Critérios de identificação e avaliação de riscos",
        "Funcionamento de equipamentos de medição de atmosferas",
        "Técnicas de trabalho seguro em espaços confinados",
        "Noções de resgate e primeiros socorros específicos",
        "Uso adequado de EPIs e EPCs para espaços confinados",
        "Procedimentos de entrada e trabalho em espaços confinados",
        "Monitoramento contínuo da atmosfera",
        "Comunicação e atuação da equipe"
    ],
    "Treinamento Ergonômico NR-17": [
        "Conceitos básicos de ergonomia",
        "Análise ergonômica do trabalho",
        "Riscos ergonômicos no ambiente laboral",
        "Mobiliário e equipamentos adequados",
        "Técnicas de levantamento e transporte de cargas",
        "Organização do tempo de trabalho",
        "Pausas para descanso e alongamento",
        "Adaptação das condições de trabalho às características psicofisiológicas"
    ],
    "NR-07 - Primeiros Socorros": [
        "Noções básicas de primeiros socorros",
        "Avaliação primária e secundária da vítima",
        "Procedimentos para parada cardiorrespiratória",
        "Controle de hemorragias e curativos",
        "Imobilização de fraturas e luxações",
        "Atendimento a queimaduras",
        "Manuseio de equipamentos de primeiros socorros",
        "Acionamento do serviço médico de emergência"
    ],
    "NR-05 - Designado CIPA": [
        "Estudo do ambiente, das condições de trabalho e riscos originados do processo produtivo",
        "Noções sobre acidentes e doenças do trabalho decorrentes de exposição aos riscos existentes na empresa",
        "Noções sobre a Síndrome da Imunodeficiência Adquirida - AIDS, e medidas de prevenção",
        "Noções sobre as legislações trabalhista e previdenciária relativas à segurança e saúde no trabalho",
        "Princípios gerais de higiene do trabalho e de medidas de controle dos riscos",
        "Organização da CIPA e outros assuntos necessários ao exercício das atribuições da Comissão",
        "Metodologia de investigação e análise de acidentes do trabalho"
    ],
    "NR-05 - CIPA": [
        "Estudo do ambiente, das condições de trabalho e riscos originados do processo produtivo",
        "Noções sobre acidentes e doenças do trabalho decorrentes de exposição aos riscos existentes na empresa",
        "Noções sobre a Síndrome da Imunodeficiência Adquirida - AIDS, e medidas de prevenção",
        "Noções sobre as legislações trabalhista e previdenciária relativas à segurança e saúde no trabalho",
        "Princípios gerais de higiene do trabalho e de medidas de controle dos riscos",
        "Organização da CIPA e outros assuntos necessários ao exercício das atribuições da Comissão",
        "Metodologia de investigação e análise de acidentes do trabalho"
    ],
    "NR-11 - Transporte, Movimentação, Armazenagem e Manuseio de Materiais": [
        "Legislação, normas regulamentadoras e responsabilidades",
        "Conceitos gerais de movimentação e transporte de cargas",
        "Tipos de equipamentos de movimentação e suas características",
        "Inspeção prévia, manutenção preventiva e check-list dos equipamentos",
        "Técnicas de amarração, eslingamento e fixação segura de cargas",
        "Estabilidade, distribuição de peso e cálculo de capacidade de carga",
        "Sinalização de segurança, isolamento de área e comunicação visual",
        "Riscos associados à movimentação e medidas de controle (EPC e EPI)",
        "Normas de segurança para armazenamento e empilhamento de materiais",
        "Procedimentos em caso de emergência, primeiros socorros e combate a incêndio"
],
    "NR-11 - Operador de Munck": [
        "Legislação específica para operação de munck",
        "Características técnicas do equipamento",
        "Inspeção e manutenção preventiva",
        "Técnicas de içamento e movimentação de cargas",
        "Sinais manuais e comunicação por rádio",
        "Cálculo de capacidade de carga e raio de operação",
        "Procedimentos de segurança em áreas urbanas",
        "Emergências e situações de risco"
    ],
    "NR-11 - Operador de Retroescavadeira": [
        "Normas regulamentadoras aplicáveis",
        "Componentes e sistemas hidráulicos",
        "Inspeção diária do equipamento",
        "Técnicas de escavação e aterramento",
        "Estabilidade do equipamento em diferentes terrenos",
        "Sinalização de área de trabalho",
        "Manutenção básica e preventiva",
        "Procedimentos de segurança específicos"
    ],
    "NR-11 - Operador de Pá Carregadeira": [
        "Legislação e normas técnicas",
        "Características técnicas da pá carregadeira",
        "Inspeção e manutenção diária",
        "Técnicas de carregamento e descarregamento",
        "Movimentação em diferentes superfícies",
        "Controle de estabilidade e centro de gravidade",
        "Comunicação e sinalização no canteiro de obras",
        "Procedimentos de emergência"
    ],
    "NR-11 -  Operador de Ponte Rolante": [
        "Legislação e normas técnicas",
        "Características técnicas da ponte rolante",
        "Inspeção e manutenção diária",
        "Técnicas de carregamento e descarregamento",
        "Movimentação em diferentes superfícies",
        "Controle de estabilidade e centro de gravidade",
        "Comunicação e sinalização no canteiro de obras",
        "Procedimentos de emergência"   
    ],
    "NR-11 -  Operador de Paleteira/Transpaleteira": [
        "Legislação e normas técnicas",
        "Características técnicas da Paleteira/Transpaleteira",
        "Inspeção e manutenção diária",
        "Técnicas de carregamento e descarregamento",
        "Movimentação em diferentes superfícies",
        "Controle de estabilidade e centro de gravidade",
        "Comunicação e sinalização no canteiro de obras",
        "Procedimentos de emergência"   
    ],
    "NR-20 - Inflamáveis Classe I": [
        "Características dos inflamáveis classe I",
        "Identificação e avaliação de riscos",
        "Procedimentos de segurança em áreas classificadas",
        "Equipamentos de proteção específicos",
        "Prevenção e combate a incêndios",
        "Armazenamento e manuseio seguro",
        "Plano de resposta a emergências",
        "Legislação específica da NR-20"
    ],
    "NR-20 - Inflamáveis Classe II": [
        "Propriedades dos inflamáveis classe II",
        "Técnicas de controle de fontes de ignição",
        "Procedimentos operacionais padronizados",
        "Sistemas de proteção contra incêndio",
        "Inspeção de equipamentos e instalações",
        "Gestão de mudanças em atividades com inflamáveis",
        "Análise preliminar de risco",
        "Treinamento de equipes de emergência"
    ],
    "NR-20 - Inflamáveis Classe III": [
        "Características dos produtos classe III",
        "Gestão de segurança em processos contínuos",
        "Procedimentos para manutenção em áreas críticas",
        "Sistemas de detecção e alarme",
        "Plano de atendimento a emergências",
        "Auditoria do sistema de gestão de segurança",
        "Análise de acidentes e incidentes",
        "Atualização tecnológica e melhores práticas"
    ],
    "IN-28 - Brigadista Orgânico": [
        "Organização e atribuições da brigada de incêndio",
        "Teoria do fogo e métodos de extinção",
        "Classes de incêndio e agentes extintores",
        "Operação de equipamentos de combate a incêndio",
        "Técnicas de evacuação e abandono de área",
        "Primeiros socorros em emergências",
        "Plano de emergência contra incêndio",
        "Simulados e exercícios práticos"
    ],
    "Direção Defensiva": [
        "Legislação de trânsito e responsabilidades do condutor",
        "Conceitos e princípios de direção defensiva",
        "Identificação de riscos e prevenção de acidentes",
        "Condições adversas: clima, iluminação, vias e trânsito",
        "Distância de segurança, tempo de reação e frenagem",
        "Ultrapassagens, cruzamentos e mudanças de faixa",
        "Condução segura em vias urbanas e rodovias",
        "Inspeção preventiva e condições de segurança do veículo",
        "Fatores humanos: fadiga, distrações, álcool e medicamentos",
        "Procedimentos em emergências e sinistros de trânsito"
    ],
    "NR-12 - Segurança no trabalho em máquinas e equipamentos": [
        "Princípios gerais da NR-12 e responsabilidades legais",
        "Reconhecimento dos riscos em máquinas e equipamentos",
        "Apreciação de risco e medidas de prevenção",
        "Sistemas de segurança: proteções fixas, móveis e intertravadas",
        "Dispositivos de partida, acionamento, parada normal e parada de emergência",
        "Arranjo físico, áreas de circulação e sinalização de segurança",
        "Instalações e dispositivos elétricos aplicados às máquinas",
        "Capacitação, autorização e procedimentos seguros de operação",
        "Inspeção, manutenção, bloqueio e etiquetagem de energias perigosas (LOTO)",
        "Acidentes com máquinas e equipamentos: prevenção, resposta a emergências e boas práticas"
    ]
}

# Caminho para o logo da empresa (ajuste conforme necessário)
LOGO_PATH = "Fortneer-Horizontal - Escuro 2.png"  # Coloque o caminho correto para o logo da empresa

# Paleta em tons de verde alinhada à identidade visual da Fortneer.
FORTNEER_VERDE = HexColor("#087D43")
FORTNEER_VERDE_ESCURO = HexColor("#07532F")
FORTNEER_FUNDO = HexColor("#FBFDFB")
FORTNEER_TEXTURA = HexColor("#EAF3EC")
FORTNEER_PONTOS = HexColor("#DCEDE1")


def draw_fortneer_background(c, width, height):
    """Textura vetorial muito suave, impressa no PDF, inclusive no verso."""
    c.saveState()

    # Base quase branca; não compromete a leitura e economiza tinta.
    c.setFillColor(FORTNEER_FUNDO)
    c.rect(0, 0, width, height, fill=1, stroke=0)

    # Linhas diagonais claras remetem a projetos técnicos/engenharia.
    c.setStrokeColor(FORTNEER_TEXTURA)
    c.setLineWidth(0.35)
    for x in range(-int(height), int(width) + 1, 43):
        c.line(x, 0, x + height, height)

    # Pontilhado geométrico delicado nos dois cantos opostos.
    c.setFillColor(FORTNEER_PONTOS)
    for coluna in range(8):
        for linha in range(6):
            c.circle(29 + coluna * 17, 25 + linha * 17, 0.85, fill=1, stroke=0)
            c.circle(width - 29 - coluna * 17,
                     height - 25 - linha * 17, 0.85, fill=1, stroke=0)

    # A moldura deve ser desenhada depois deste fundo.
    c.restoreState()


def draw_fortneer_border(c, width, height):
    c.saveState()
    c.setStrokeColor(FORTNEER_VERDE)
    c.setLineWidth(10)
    c.rect(0, 0, width, height)
    c.restoreState()


def draw_right_block(c, x_right, top_y, width, items):
    """Desenha textos alinhados por uma mesma margem direita.

    `items` contém pares (texto, estilo, espaço após o item).
    Os parágrafos podem quebrar linhas sem ultrapassar a margem.
    """
    for text, style, gap in items:
        paragraph = Paragraph(text, style)
        _, paragraph_height = paragraph.wrap(width, 80)
        top_y -= paragraph_height
        paragraph.drawOn(c, x_right - width, top_y)
        top_y -= gap
    return top_y

# Função para gerar a página de verso com conteúdo programático
def generate_back_page(c, training_name, width, height, margin):
    # Desenhar a textura e, por cima dela, a moldura verde.
    draw_fortneer_background(c, width, height)
    draw_fortneer_border(c, width, height)
    
    # Título do conteúdo programático
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(width/2, height - margin - 50, "CONTEÚDO PROGRAMÁTICO")
    
    # Nome do treinamento
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(width/2, height - margin - 80, training_name)
    
    # Conteúdo programático
    c.setFont("Helvetica", 12)
    y_position = height - margin - 120
    
    # Verifica se existe conteúdo programático para o treinamento
    if training_name in conteudos_programaticos:
        conteudos = conteudos_programaticos[training_name]
        for i, conteudo in enumerate(conteudos):
            if y_position < margin + 50:
                c.showPage()
                # A textura também aparece em páginas adicionais do verso.
                draw_fortneer_background(c, width, height)
                draw_fortneer_border(c, width, height)
                y_position = height - margin - 50
                
            c.drawString(margin + 20, y_position, f"{i+1}. {conteudo}")
            y_position -= 20
    else:
        c.drawString(margin + 20, y_position, "Conteúdo programático não disponível para este treinamento.")


# Página adicional ao final do PDF, exclusiva para assinatura digital.
def draw_final_signature_page(c, width, height):
    """Apresenta somente a área de assinatura do responsável.

    Esta página é adicionada uma única vez depois de todos os certificados.
    A assinatura criptográfica será aplicada posteriormente pelo responsável,
    usando o software de assinatura digital de sua preferência.
    """
    draw_fortneer_background(c, width, height)
    draw_fortneer_border(c, width, height)

    # Campo visual amplo e centralizado para posicionamento da assinatura digital.
    field_width = 15.5 * cm
    field_height = 5.0 * cm
    field_x = (width - field_width) / 2
    field_y = (height - field_height) / 2 - 0.25 * cm

    c.saveState()
    c.setFont("Helvetica-Bold", 14)
    c.setFillColor(FORTNEER_VERDE_ESCURO)
    c.drawCentredString(
        width / 2,
        field_y + field_height + 0.85 * cm,
        "ASSINATURA DIGITAL DO RESPONSÁVEL",
    )

    c.setFillColor(HexColor("#FFFFFF"))
    c.setStrokeColor(FORTNEER_VERDE_ESCURO)
    c.setLineWidth(0.8)
    c.roundRect(
        field_x,
        field_y,
        field_width,
        field_height,
        6,
        fill=1,
        stroke=1,
    )
    c.restoreState()

# Função para gerar o PDF
def generate_pdf(participants, training_name, company, date, hours, instructor, observations):
    pdf_buffer = io.BytesIO()
    c = canvas.Canvas(pdf_buffer, pagesize=landscape(A4))  # Modo paisagem
    
    # Definir margens (2 cm em todas as bordas)
    margin = 2 * cm
    width, height = landscape(A4)  # Largura e altura invertidas

    # Estilos de texto
    styles = getSampleStyleSheet()
    title_style = styles["Title"]
    body_style = styles["BodyText"]
    # Criar estilos próprios (sem alterar os estilos compartilhados do ReportLab).
    signature_style = ParagraphStyle(
        "FortneerSignature",
        parent=body_style,
        fontName="Helvetica-Bold",
        alignment=TA_RIGHT,
        textColor=FORTNEER_VERDE_ESCURO,
    )
    right_style = ParagraphStyle(
        "FortneerRight",
        parent=body_style,
        alignment=TA_RIGHT,
    )

    # Adicionar conteúdo do certificado para cada participante
    for participant in participants:
        # Textura sutil de fundo, com a moldura verde na camada superior.
        draw_fortneer_background(c, width, height)
        draw_fortneer_border(c, width, height)

        # Adicionar logo (se existir)
        try:
            logo = ImageReader(LOGO_PATH)
            # Definir o tamanho da logo
            logo_width = 259  # Largura da logo
            logo_height = 67  # Altura da logo
            # Posicionar a logo no canto esquerdo superior
            logo_x = margin  # Alinhado à esquerda, respeitando a margem
            logo_y = height - margin - logo_height  # Alinhado ao topo, respeitando a margem
            c.drawImage(logo, logo_x, logo_y, width=logo_width, height=logo_height)
        except Exception as e:
            st.warning(f"Não foi possível carregar o logo: {e}")

        # Título do certificado
        title = Paragraph("CERTIFICADO DE PARTICIPAÇÃO", title_style)
        title.wrapOn(c, width - 2 * margin, height)
        title.drawOn(c, margin, height - margin - 100 - logo_height)  # Ajuste para não sobrepor a logo

        # Texto do certificado
        text = f"""
        Certificamos que <b>{participant}</b> participou do <b>Treinamento de {training_name}</b>, 
        realizado pela empresa <b>{company}</b>, na data de <b>{date}</b>, 
        perfazendo um total de <b>{hours} horas de atividades</b>.
        """
        paragraph = Paragraph(text, body_style)
        paragraph.wrapOn(c, width - 2 * margin, height)
        paragraph.drawOn(c, margin, height - margin - 200 - logo_height)  # Ajuste para não sobrepor a logo

        # Adicionar observações se fornecidas
        if observations:
            obs_y_position = height - margin - 250 - logo_height
            obs_text = f"<b>Observações:</b> {observations}"
            obs_paragraph = Paragraph(obs_text, body_style)
            obs_paragraph.wrapOn(c, width - 2 * margin, height)
            obs_paragraph.drawOn(c, margin, obs_y_position)

        # Data e responsável: bloco inteiro no canto inferior direito.
        # O alinhamento é pelo extremo direito, mesmo com nomes extensos.
        right_edge = width - margin
        right_block_width = 11.5 * cm
        location_date = f"<b>{city}, {formatar_data_pt(date)}.</b>"
        draw_right_block(
            c,
            x_right=right_edge,
            top_y=margin + 135,
            width=right_block_width,
            items=[(location_date, right_style, 32)],
        )

        # Espaço para assinatura manuscrita acima da identificação.
        line_right = right_edge
        line_left = right_edge - 8.0 * cm
        c.saveState()
        c.setStrokeColor(FORTNEER_VERDE_ESCURO)
        c.setLineWidth(0.65)
        c.line(line_left, margin + 96, line_right, margin + 96)
        c.restoreState()

        draw_right_block(
            c,
            x_right=right_edge,
            top_y=margin + 87,
            width=right_block_width,
            items=[
                (f"<b>{instructor['name']}</b>", signature_style, 4),
                (f"{instructor['role']}", right_style, 4),
                (f"{instructor['registration']}", right_style, 0),
            ],
        )
        
        # Nova página para o conteúdo programático (verso)
        c.showPage()
        generate_back_page(c, training_name, width, height, margin)
        
        # Nova página para o próximo participante
        c.showPage()

    # ÚNICA página extra, ao final de TODOS os certificados.
    # Não modifica a frente, o verso ou a assinatura impressa do técnico.
    draw_final_signature_page(c, width, height)

    c.save()
    pdf_buffer.seek(0)
    return pdf_buffer

# CSS personalizado para melhorar a interface
st.markdown(
    """
    <style>
    .stApp {
        background-color: #f4f4f4;
        font-family: 'Arial', sans-serif;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 5px;
        padding: 10px 20px;
        font-size: 16px;
    }
    .stButton>button:hover {
        background-color: #45a049;
    }
    .stTextInput>div>div>input, .stDateInput>div>div>input, .stNumberInput>div>div>input {
        border-radius: 5px;
        border: 1px solid #ccc;
        padding: 10px;
    }
    .stSelectbox>div>div>div {
        border-radius: 5px;
        border: 1px solid #ccc;
        padding: 10px;
    }
    .stTextArea>div>div>textarea {
        border-radius: 5px;
        border: 1px solid #ccc;
        padding: 10px;
    }
    .stMarkdown h1 {
        color: #333;
        font-size: 28px;
        font-weight: bold;
    }
    .stMarkdown h2 {
        color: #555;
        font-size: 24px;
        font-weight: bold;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Logo da Fortneer no topo da página
st.image("Fortneer-Horizontal - Escuro 2.png", width=300)  # Ajuste o caminho e o tamanho conforme necessário

# Título da aplicação
st.title("Gerador de Certificados de Participação")
st.markdown("Preencha os campos abaixo para gerar certificados de participação.")

# Opções de treinamento
training_options = [
    "NR-01",
    "NR-06",
    "NR-01 e NR-06",
    "NR-35 (Trabalho em Altura)",
    "NR-33 (Trabalho em Espaço Confinado)",
    "Treinamento Ergonômico NR-17",
    "NR-07 - Primeiros Socorros",
    "NR-05 - Designado CIPA",
    "NR-05 - CIPA",
    "NR-11 - Transporte, Movimentação, Armazenagem e Manuseio de Materiais",
    "NR-11 - Operador de Empilhadeira",
    "NR-11 - Operador de Munck",
    "NR-11 -  Operador de Paleteira/Transpaleteira",
    "NR-11 -  Operador de Ponte Rolante",
    "NR-11 - Operador de Retroescavadeira",
    "NR-11 - Operador de Pá Carregadeira",
    "NR-12 - Segurança no trabalho em máquinas e equipamentos",
    "NR-20 - Inflamáveis Classe I",
    "NR-20 - Inflamáveis Classe II",
    "NR-20 - Inflamáveis Classe III",
    "IN-28 - Brigadista Orgânico",
    "Direção Defensiva"
]

# Opções de instrutores
instructors = [
    {
        "name": "Gian Sehenen Garcia",
        "role": "Técnico em Segurança do Trabalho",
        "registration": "MTE/SC.000785.4"
    },
    {
        "name": "Fabiana Mufatto Saviato Cardoso",
        "role": "Engenheira de Segurança do Trabalho",
        "registration": "CREA/SC.092791-5"
    },
    {
    "name": "Allan Douglas Dos Santos",
        "role": "Técnico em Segurança do Trabalho",
        "registration": "MTE/PR.0016043"
    },
    {
        "name": "Kelvin de Macedo",
        "role": "Técnico em Segurança do Trabalho",
        "registration": "MTE/SC.0039941"
    },
    {
        "name": "Karina Locatelli",
        "role": "Técnico em Segurança do Trabalho",
        "registration": "MTE/SC.0006216"
    },
    {
        "name": "José Vilmar Krutli",
        "role": "Técnico em Segurança do Trabalho",
        "registration": "MTE/SC.00019615"
    },
    { "name": "Júnior Dreissig",
      "role": "Técnico em Segurança do Trabalho",
      "registration": "MTE/PR.0016206D"
     },
    { "name": "Elaine Külkamp Silveira",
      "role": "Fisioterapeuta Ergonomista",
      "registration": "CREFITO 98950-F"
     }

]

# Entrada de dados
st.header("Informações do Treinamento")
training_name = st.selectbox("Qual Treinamento?", options=training_options)  # Selectbox para escolher o treinamento
company = st.text_input("Nome da empresa?")
date = st.date_input("Data de realização", datetime.now())
hours = st.number_input("Carga horária (horas)", min_value=1, step=1)
city = st.text_input("Cidade de realização do Treinamento")

# NOVO CAMPO: Observações
st.header("Observações")
observations = st.text_area("Observações (opcional)", 
                           placeholder="Digite aqui qualquer observação adicional que deva constar no certificado...",
                           height=100)

# Seleção do instrutor
st.header("Informações do Instrutor")
instructor_options = [f"{instructor['name']} - {instructor['role']}" for instructor in instructors]
selected_instructor = st.selectbox("Selecione o Instrutor", options=instructor_options)
instructor = next((i for i in instructors if f"{i['name']} - {i['role']}" == selected_instructor), None)

# Entrada de participantes
st.header("Participantes")
participants = st.text_area("Nomes dos participantes (um por linha)").split("\n")

# Remover linhas vazias (caso o usuário tenha pressionado Enter sem digitar nada)
participants = [p.strip() for p in participants if p.strip()]

# Gerar PDF
st.header("Gerar Certificados")
if st.button("Gerar Certificados"):
    if not training_name or not company or not participants or not instructor:
        st.error("Por favor, preencha todos os campos obrigatórios.")
    else:
        pdf_buffer = generate_pdf(participants, training_name, company, date.strftime("%d/%m/%Y"), hours, instructor, observations)
        st.success("Certificados gerados com sucesso!")
        st.download_button(
            label="Baixar Certificados",
            data=pdf_buffer,
            file_name="certificados.pdf",
            mime="application/pdf",
        )


