import json
import os

# 1. PROCESSOS DO REPOSITÓRIO (APENAS PROCESSOS COM BASE DE CONHECIMENTO PRONTA + EXCEÇÃO DE TERCEIRIZADOS)
processos = [
    # =========================================================================
    # FRENTE DE COMPRAS (7 processos: 4 do Macroprocesso Licitatório + 3 do PCA)
    # =========================================================================
    {
        "codigo": "COM-001",
        "nome": "Dispensa de Licitação",
        "frente": "Compras",
        "frentes_relacionadas": ["Compras"],
        "unidade": "SESAP/RN — Unidades Demandantes, UNIL, Assessoria Jurídica e Setores de Compras",
        "nivel": "Tático",
        "descricao": "Subprocesso do Macroprocesso de Processos Licitatórios destinado à contratação direta por dispensa de licitação, com instrução de DFD, pesquisa mercadológica, análise jurídica, conformidade, publicação no DOE/PNCP e empenho.",
        "escopo": "Abrange desde o levantamento da demanda e formalização no SEI até o parecer jurídico, despacho decisório, publicação e emissão de empenho/contrato.",
        "objetivo": "Padronizar o rito de contratação direta por dispensa de licitação conforme a Lei nº 14.133/2021, garantindo conformidade legal, rastreabilidade e celeridade.",
        "has_as_is": True,
        "has_to_be": False,
        "has_pop": True,
        "status": "Validado",
        "sistema": "SEI / SIPAC / PNCP",
        "versao": "1.0",
        "ultima_atualizacao": "2026-11-19",
        "link_fluxograma_as_is": "https://pipolo-lab.github.io/Processos-Licitatorios/",
        "link_fluxograma_to_be": None,
        "link_base_conhecimento": "reports/Base de Conhecimento - Macroprocesso de Processos Licitatorios SESAP-RN.pdf",
        "base_normativa": "Lei Federal nº 14.133/2021 (arts. 72 e 75); Decreto Estadual RN nº 32.449/2023; Lei Complementar nº 101/2000; Lei nº 4.320/1964.",
        "historico_versoes": [
            {
                "versao": "1.0",
                "data": "19/11/2026",
                "alteracao": "Publicação oficial da Base de Conhecimento do Macroprocesso de Processos Licitatórios (Dispensa de Licitação) com fluxo de atividades, indicadores e riscos.",
                "motivacao": "Formalização institucional da Base de Conhecimento",
                "responsavel": "Central de Compras / UNIL — SESAP/RN"
            }
        ]
    },
    {
        "codigo": "COM-002",
        "nome": "Pregão Eletrônico e Registro de Preços",
        "frente": "Compras",
        "frentes_relacionadas": ["Compras"],
        "unidade": "SESAP/RN — Unidades Demandantes, UNIL, Assessoria Jurídica e Setores de Compras",
        "nivel": "Estratégico",
        "descricao": "Subprocesso do Macroprocesso de Processos Licitatórios voltado à aquisição de bens e serviços comuns via Pregão Eletrônico, abrangendo preparação, pesquisa mercadológica, análise jurídica, disputa, conformidade (UCI), empenho e publicação no DOE/PNCP.",
        "escopo": "Da elaboração do DFD e consolidação de requisitos até a assinatura, publicação no DOE/PNCP e encaminhamento para gestão do contrato.",
        "objetivo": "Garantir economicidade em escala, transparência e conformidade jurídica na condução de pregões eletrônicos na SESAP/RN.",
        "has_as_is": True,
        "has_to_be": False,
        "has_pop": True,
        "status": "Validado",
        "sistema": "SEI / Compras.gov.br / PNCP",
        "versao": "1.0",
        "ultima_atualizacao": "2026-11-19",
        "link_fluxograma_as_is": "https://pipolo-lab.github.io/Processos-Licitatorios/",
        "link_fluxograma_to_be": None,
        "link_base_conhecimento": "reports/Base de Conhecimento - Macroprocesso de Processos Licitatorios SESAP-RN.pdf",
        "base_normativa": "Lei Federal nº 14.133/2021 (arts. 17, 18 e 28); Decreto Estadual RN nº 32.449/2023; Lei Complementar nº 101/2000; Lei nº 4.320/1964.",
        "historico_versoes": [
            {
                "versao": "1.0",
                "data": "19/11/2026",
                "alteracao": "Publicação oficial da Base de Conhecimento do Macroprocesso de Processos Licitatórios (Pregão Eletrônico) com fluxograma BPMN, indicadores e matriz de riscos.",
                "motivacao": "Formalização institucional da Base de Conhecimento",
                "responsavel": "Central de Compras / UNIL — SESAP/RN"
            }
        ]
    },
    {
        "codigo": "COM-003",
        "nome": "Credenciamento de Serviços de Saúde",
        "frente": "Compras",
        "frentes_relacionadas": ["Compras"],
        "unidade": "SESAP/RN — Unidades Demandantes, UNIL, GCON e Assessoria Jurídica",
        "nivel": "Tático",
        "descricao": "Subprocesso do Macroprocesso de Processos Licitatórios relativo ao procedimento auxiliar de credenciamento aberto de prestadores, abrangendo abertura no SEI, declaração orçamentária, minuta de edital e contrato, parecer jurídico, habilitação e publicação.",
        "escopo": "Da abertura do processo no SEI com DFD, ETP, TR e análise de riscos até a publicação do resultado e comunicação à unidade demandante para contratação.",
        "objetivo": "Estruturar e padronizar o fluxo de credenciamento de serviços essenciais de saúde complementar ao SUS no âmbito estadual.",
        "has_as_is": True,
        "has_to_be": False,
        "has_pop": True,
        "status": "Validado",
        "sistema": "SEI / SIPAC / PNCP",
        "versao": "1.0",
        "ultima_atualizacao": "2026-11-19",
        "link_fluxograma_as_is": "https://pipolo-lab.github.io/Processos-Licitatorios/",
        "link_fluxograma_to_be": None,
        "link_base_conhecimento": "reports/Base de Conhecimento - Macroprocesso de Processos Licitatorios SESAP-RN.pdf",
        "base_normativa": "Lei Federal nº 14.133/2021 (arts. 78, I e 79); Decreto Estadual RN nº 32.449/2023; Lei Complementar nº 101/2000.",
        "historico_versoes": [
            {
                "versao": "1.0",
                "data": "19/11/2026",
                "alteracao": "Publicação oficial da Base de Conhecimento do Macroprocesso de Processos Licitatórios (Credenciamento) com fluxograma BPMN, agentes, indicadores e riscos.",
                "motivacao": "Formalização institucional da Base de Conhecimento",
                "responsavel": "Central de Compras / UNIL — SESAP/RN"
            }
        ]
    },
    {
        "codigo": "COM-004",
        "nome": "Inexigibilidade de Licitação",
        "frente": "Compras",
        "frentes_relacionadas": ["Compras"],
        "unidade": "SESAP/RN — Unidades Demandantes, Setores de Compras, ASSEJUR, PGE e UCI",
        "nivel": "Tático",
        "descricao": "Subprocesso do Macroprocesso de Processos Licitatórios aplicável às contratações diretas por inviabilidade de competição, contemplando instrução documental, pesquisa de preços, disponibilidade orçamentária, parecer jurídico, conformidade e publicação no DOE/PNCP.",
        "escopo": "Do recebimento da demanda com carta de exclusividade e justificativa até a publicação da inexigibilidade no DOE/PNCP, empenho e comunicação ao TCE.",
        "objetivo": "Assegurar rigor jurídico, conformidade documental e rastreabilidade nos procedimentos de inexigibilidade de licitação.",
        "has_as_is": True,
        "has_to_be": False,
        "has_pop": True,
        "status": "Validado",
        "sistema": "SEI / SIPAC / PNCP",
        "versao": "1.0",
        "ultima_atualizacao": "2026-11-19",
        "link_fluxograma_as_is": "https://pipolo-lab.github.io/Processos-Licitatorios/",
        "link_fluxograma_to_be": None,
        "link_base_conhecimento": "reports/Base de Conhecimento - Macroprocesso de Processos Licitatorios SESAP-RN.pdf",
        "base_normativa": "Lei Federal nº 14.133/2021 (arts. 72 e 74); Decreto Estadual RN nº 32.449/2023; Lei nº 4.320/1964.",
        "historico_versoes": [
            {
                "versao": "1.0",
                "data": "19/11/2026",
                "alteracao": "Publicação oficial da Base de Conhecimento do Macroprocesso de Processos Licitatórios (Inexigibilidade de Licitação) com fluxograma BPMN e controles.",
                "motivacao": "Formalização institucional da Base de Conhecimento",
                "responsavel": "Central de Compras / UNIL — SESAP/RN"
            }
        ]
    },
    {
        "codigo": "COM-005",
        "nome": "Planejamento e Gestão do Plano de Contratações Anual (PCA)",
        "frente": "Compras",
        "frentes_relacionadas": ["Compras"],
        "unidade": "Central de Compras / COADI — SESAP/RN",
        "nivel": "Estratégico",
        "descricao": "Macroprocesso de Planejamento das Contratações Públicas que reúne as fases de planejamento, monitoramento e consolidação das demandas de contratação da SESAP/RN, culminando na publicação oficial do PCA.",
        "escopo": "Abrange desde o início do planejamento anual e consolidação das necessidades das unidades demandantes até a publicação oficial do Plano de Contratações Anual.",
        "objetivo": "Integrar e governar o ciclo completo do Plano de Contratações Anual da Secretaria, elevando a previsibilidade orçamentária e reduzindo compras emergenciais.",
        "has_as_is": True,
        "has_to_be": False,
        "has_pop": True,
        "status": "Validado",
        "sistema": "PNCP / SEI / Dashboard PCA",
        "versao": "1.0",
        "ultima_atualizacao": "2026-08",
        "link_fluxograma_as_is": "reports/Base de Conhecimento - Planejamento e Gestao do PCA.pdf#page=4",
        "link_fluxograma_to_be": None,
        "link_base_conhecimento": "reports/Base de Conhecimento - Planejamento e Gestao do PCA.pdf",
        "base_normativa": "Lei Federal nº 14.133/2021 (Nova Lei de Licitações e Contratos Administrativos).",
        "historico_versoes": [
            {
                "versao": "1.0",
                "data": "08/2026",
                "alteracao": "Publicação da Base de Conhecimento do Macroprocesso de Planejamento e Gestão do PCA com fluxograma BPMN, indicadores e mapeamento de riscos.",
                "motivacao": "Estruturação formal do Macroprocesso do PCA",
                "responsavel": "Central de Compras / COADI — SESAP/RN"
            }
        ]
    },
    {
        "codigo": "COM-006",
        "nome": "Fase de Planejamento do Plano de Contratações Anual (PCA)",
        "frente": "Compras",
        "frentes_relacionadas": ["Compras"],
        "unidade": "Equipe de Planejamento / Central de Compras — SESAP/RN",
        "nivel": "Tático",
        "descricao": "Processo detalhado de levantamento, cadastro de DFDs no PNCP, consolidação e análise de demandas das unidades, cálculo de valores médios, verificação de compatibilidade orçamentária, aprovação pelo Gabinete/SEAD e publicação do PCA.",
        "escopo": "Inicia no cadastro da agenda no PNCP e comunicação às áreas técnicas e encerra na publicação da versão aprovada e revisada do PCA no portal.",
        "objetivo": "Padronizar as 23 atividades da fase de planejamento do PCA, assegurando priorização criteriosa e compatibilidade orçamentária das contratações.",
        "has_as_is": True,
        "has_to_be": False,
        "has_pop": True,
        "status": "Validado",
        "sistema": "PNCP / SEI / Planilhas Consolidadas",
        "versao": "1.0",
        "ultima_atualizacao": "2026-08",
        "link_fluxograma_as_is": "reports/Base de Conhecimento - Fase de Planejamento do PCA.pdf#page=4",
        "link_fluxograma_to_be": None,
        "link_base_conhecimento": "reports/Base de Conhecimento - Fase de Planejamento do PCA.pdf",
        "base_normativa": "Lei Federal nº 14.133/2021.",
        "historico_versoes": [
            {
                "versao": "1.0",
                "data": "08/2026",
                "alteracao": "Publicação da Base de Conhecimento da Fase de Planejamento do PCA com fluxograma BPMN completo, 23 etapas descritas, indicadores e riscos.",
                "motivacao": "Formalização do subprocesso de planejamento do PCA",
                "responsavel": "Equipe de Planejamento — SESAP/RN"
            }
        ]
    },
    {
        "codigo": "COM-007",
        "nome": "Monitoramento do Plano de Contratações Anual (PCA)",
        "frente": "Compras",
        "frentes_relacionadas": ["Compras"],
        "unidade": "Equipe de Planejamento / Central de Compras — SESAP/RN",
        "nivel": "Tático",
        "descricao": "Acompanhamento contínuo da execução do PCA por meio da extração de dados do PNCP, segregação de itens por área técnica, elaboração do calendário de compras, preenchimento de status e atualização do dashboard de monitoramento.",
        "escopo": "Da extração anual dos dados no PNCP até o encerramento do período de vigência do PCA, com atualização contínua pelas áreas técnicas e painel gerencial.",
        "objetivo": "Assegurar visibilidade sobre o andamento das contratações previstas no calendário de compras e identificar tempestivamente desvios e atrasos.",
        "has_as_is": True,
        "has_to_be": False,
        "has_pop": True,
        "status": "Validado",
        "sistema": "PNCP / Dashboard PCA / Planilhas",
        "versao": "1.0",
        "ultima_atualizacao": "2026-08",
        "link_fluxograma_as_is": "reports/Base de Conhecimento - Monitoramento do PCA.pdf#page=4",
        "link_fluxograma_to_be": None,
        "link_base_conhecimento": "reports/Base de Conhecimento - Monitoramento do PCA.pdf",
        "base_normativa": "Lei Federal nº 14.133/2021.",
        "historico_versoes": [
            {
                "versao": "1.0",
                "data": "08/2026",
                "alteracao": "Publicação da Base de Conhecimento de Monitoramento do PCA com fluxograma BPMN, rotina de atualização de dashboard, indicadores e riscos.",
                "motivacao": "Formalização do subprocesso de monitoramento do PCA",
                "responsavel": "Equipe de Planejamento — SESAP/RN"
            }
        ]
    },

    # =========================================================================
    # FRENTE DE AQUISIÇÕES (4 subprocessos do Macroprocesso de Aquisição de Materiais)
    # =========================================================================
    {
        "codigo": "AQU-001",
        "nome": "Aquisição de Materiais de Consumo",
        "frente": "Aquisições",
        "frentes_relacionadas": ["Aquisições"],
        "unidade": "SAS / Almoxarifado Central / Unidades Beneficiadas — SESAP/RN",
        "nivel": "Estratégico",
        "descricao": "Subprocesso do Macroprocesso de Aquisição de Materiais abrangendo levantamento de consumo das unidades, compra via Ata de Registro de Preços, recebimento pelo Almoxarifado Central e distribuição mediante solicitação no SIPAC.",
        "escopo": "Inicia no levantamento de consumo pela SAS e encerra no recebimento e registro dos materiais pelas unidades beneficiadas no SIPAC.",
        "objetivo": "Garantir o abastecimento contínuo e rastreável de materiais de consumo e insumos essenciais à rede estadual de saúde.",
        "has_as_is": True,
        "has_to_be": False,
        "has_pop": True,
        "status": "Validado",
        "sistema": "SIPAC / SEI",
        "versao": "1.0",
        "ultima_atualizacao": "2026-11-19",
        "link_fluxograma_as_is": "https://pipolo-lab.github.io/Fluxograma---Aquisi-es---Materiais-de-Consumo-/",
        "link_fluxograma_to_be": None,
        "link_base_conhecimento": "reports/Base de Conhecimento - Macroprocesso de Aquisicao de Materiais SESAP-RN.pdf",
        "base_normativa": "Lei Federal nº 14.133/2021; Decreto Estadual RN nº 32.449/2023; Lei nº 4.320/1964; Portaria STN nº 448/2002.",
        "historico_versoes": [
            {
                "versao": "1.0",
                "data": "19/11/2026",
                "alteracao": "Publicação oficial da Base de Conhecimento do Macroprocesso de Aquisição de Materiais (Materiais de Consumo) com fluxograma BPMN, indicadores e riscos.",
                "motivacao": "Formalização institucional da Base de Conhecimento",
                "responsavel": "SAS / Almoxarifado Central — SESAP/RN"
            }
        ]
    },
    {
        "codigo": "AQU-002",
        "nome": "Aquisição de Gêneros Alimentícios",
        "frente": "Aquisições",
        "frentes_relacionadas": ["Aquisições"],
        "unidade": "SUAUP / UCI / ET GAB / UNIFIN / Unidades Beneficiadas — SESAP/RN",
        "nivel": "Tático",
        "descricao": "Subprocesso do Macroprocesso de Aquisição de Materiais destinado à licitação, registro de preços, aquisição pontual ou gradual, recebimento de mercadorias e notas fiscais nas unidades, análise de conformidade (UCI) e liquidação financeira.",
        "escopo": "Da realização do pregão e Ata de Registro de Preços até a emissão do relatório de conformidade pela UCI, despacho decisório e pagamento pela UNIFIN.",
        "objetivo": "Assegurar o fornecimento regular e em conformidade sanitária e fiscal de gêneros alimentícios às unidades hospitalares estaduais.",
        "has_as_is": True,
        "has_to_be": False,
        "has_pop": True,
        "status": "Validado",
        "sistema": "SEI / SIPAC",
        "versao": "1.0",
        "ultima_atualizacao": "2026-11-19",
        "link_fluxograma_as_is": "https://sesapbpm.github.io/G-nerosAliment-cios/#list/",
        "link_fluxograma_to_be": None,
        "link_base_conhecimento": "reports/Base de Conhecimento - Macroprocesso de Aquisicao de Materiais SESAP-RN.pdf",
        "base_normativa": "Lei Federal nº 14.133/2021; Decreto Estadual RN nº 32.449/2023; Portaria STN nº 448/2002; Portaria Interministerial STN/SOF nº 163/2001.",
        "historico_versoes": [
            {
                "versao": "1.0",
                "data": "19/11/2026",
                "alteracao": "Publicação oficial da Base de Conhecimento do Macroprocesso de Aquisição de Materiais (Gêneros Alimentícios) com fluxograma BPMN e fluxo de atividades.",
                "motivacao": "Formalização institucional da Base de Conhecimento",
                "responsavel": "SUAUP / CAS — SESAP/RN"
            }
        ]
    },
    {
        "codigo": "AQU-003",
        "nome": "Aquisição de Bens Permanentes",
        "frente": "Aquisições",
        "frentes_relacionadas": ["Aquisições"],
        "unidade": "CAES / GAES / Almoxarifado / Patrimônio — SESAP/RN",
        "nivel": "Tático",
        "descricao": "Subprocesso do Macroprocesso de Aquisição de Materiais voltado ao planejamento de equipamentos pela CAES, compra pela GAES, recebimento diferenciado (pequeno e grande porte), cadastro patrimonial no SIPAC, distribuição e acompanhamento contratual.",
        "escopo": "Desde o planejamento dos bens permanentes a adquirir até o registro patrimonial no SIPAC e atesto de recebimento pela unidade beneficiada.",
        "objetivo": "Garantir rastreabilidade patrimonial completa, conformidade no recebimento e controle eficaz de equipamentos permanentes na rede de saúde.",
        "has_as_is": True,
        "has_to_be": False,
        "has_pop": True,
        "status": "Validado",
        "sistema": "SIPAC / SEI",
        "versao": "1.0",
        "ultima_atualizacao": "2026-11-19",
        "link_fluxograma_as_is": "https://pipolo-lab.github.io/Fluxograma---Aquisi-es---Materiais-de-Consumo-/",
        "link_fluxograma_to_be": None,
        "link_base_conhecimento": "reports/Base de Conhecimento - Macroprocesso de Aquisicao de Materiais SESAP-RN.pdf",
        "base_normativa": "Lei Federal nº 14.133/2021; Decreto Estadual RN nº 32.449/2023; Lei nº 4.320/1964; Portaria STN nº 448/2002.",
        "historico_versoes": [
            {
                "versao": "1.0",
                "data": "19/11/2026",
                "alteracao": "Publicação oficial da Base de Conhecimento do Macroprocesso de Aquisição de Materiais (Bens Permanentes) com fluxograma BPMN e rastreabilidade patrimonial.",
                "motivacao": "Formalização institucional da Base de Conhecimento",
                "responsavel": "CAES / GAES / Patrimônio — SESAP/RN"
            }
        ]
    },
    {
        "codigo": "AQU-004",
        "nome": "Aquisição de OPME (Órteses, Próteses e Materiais Especiais)",
        "frente": "Aquisições",
        "frentes_relacionadas": ["Aquisições"],
        "unidade": "Unidades Beneficiadas / Compras / Auditoria / Financeiro / Fiscais — SESAP/RN",
        "nivel": "Estratégico",
        "descricao": "Subprocesso do Macroprocesso de Aquisição de Materiais cobrindo análise de capacidade e demanda de OPME, contratação via credenciamento, recebimento e faturamento do material utilizado em centro cirúrgico, auditoria por amostragem, pagamento e fiscalização.",
        "escopo": "Do planejamento da demanda cirúrgica eletiva e de urgência até a auditoria do faturamento, liquidação financeira e fiscalização contratual.",
        "objetivo": "Garantir a disponibilidade tempestiva, auditoria documental rigorosa e conformidade financeira no fornecimento de OPME.",
        "has_as_is": True,
        "has_to_be": False,
        "has_pop": True,
        "status": "Validado",
        "sistema": "SEI / SIPAC / Prontuário",
        "versao": "1.0",
        "ultima_atualizacao": "2026-11-19",
        "link_fluxograma_as_is": "https://sesapbpm.github.io/OPME/",
        "link_fluxograma_to_be": None,
        "link_base_conhecimento": "reports/Base de Conhecimento - Macroprocesso de Aquisicao de Materiais SESAP-RN.pdf",
        "base_normativa": "Lei Federal nº 14.133/2021; Decreto Estadual RN nº 32.449/2023; Normas sanitárias e orientações do Ministério da Saúde aplicáveis a OPME.",
        "historico_versoes": [
            {
                "versao": "1.0",
                "data": "19/11/2026",
                "alteracao": "Publicação oficial da Base de Conhecimento do Macroprocesso de Aquisição de Materiais (OPME) com fluxograma BPMN, indicadores e mapeamento de riscos.",
                "motivacao": "Formalização institucional da Base de Conhecimento",
                "responsavel": "CAS / Auditoria / Fiscais — SESAP/RN"
            }
        ]
    },

    # =========================================================================
    # FRENTE DE CUSTOS (3 documentos oficiais de Base de Conhecimento ApuraSUS)
    # =========================================================================
    {
        "codigo": "CUS-001",
        "nome": "Adesão e Parametrização Inicial da Unidade ao PNGC/ApuraSUS",
        "frente": "Custos",
        "frentes_relacionadas": ["Custos"],
        "unidade": "Direção e Gerência de Custos da Unidade / NES-DPLAN — SESAP/RN",
        "nivel": "Estratégico",
        "descricao": "Adesão da unidade de saúde ao Programa Nacional de Gestão de Custos (PNGC), liberação de acesso ao ApuraSUS via SCPA e configuração da estrutura de custos (centros de custo, itens de custo, itens de produção e critérios de rateio).",
        "escopo": "Ocorre na adesão inicial da unidade (assinatura do Termo de Compromisso e indicação de comissão local) até a primeira apuração, ou quando sua estrutura muda.",
        "objetivo": "Estruturar e padronizar o cadastramento inicial das unidades hospitalares no ApuraSUS em conformidade com os Manuais SESAP-RN 2024.",
        "has_as_is": True,
        "has_to_be": False,
        "has_pop": True,
        "status": "Validado",
        "sistema": "ApuraSUS / SCPA / DATASUS",
        "versao": "1.0",
        "ultima_atualizacao": "2026-11-13",
        "link_fluxograma_as_is": "reports/Base de Conhecimento - Adesao e Parametrizacao Inicial PNGC ApuraSUS.pdf#page=3",
        "link_fluxograma_to_be": None,
        "link_base_conhecimento": "reports/Base de Conhecimento - Adesao e Parametrizacao Inicial PNGC ApuraSUS.pdf",
        "base_normativa": "Portaria GM/MS nº 55/2018 (institui o PNGC e o ApuraSUS); Portaria-SEI SESAP-RN nº 2.629/2023; Manuais SESAP-RN 2024.",
        "historico_versoes": [
            {
                "versao": "1.0",
                "data": "13/11/2026",
                "alteracao": "Publicação oficial da Base de Conhecimento de Adesão e Parametrização Inicial ao PNGC/ApuraSUS com fluxograma BPMN, indicadores e riscos.",
                "motivacao": "Formalização institucional da Base de Conhecimento",
                "responsavel": "NES / DPLAN — SESAP/RN"
            }
        ]
    },
    {
        "codigo": "CUS-002",
        "nome": "Apuração Mensal de Custos Hospitalares no ApuraSUS",
        "frente": "Custos",
        "frentes_relacionadas": ["Custos"],
        "unidade": "Gerência/Núcleo de Custos da Unidade Hospitalar / NES-DPLAN — SESAP/RN",
        "nivel": "Operacional",
        "descricao": "Apuração mensal dos custos da unidade de saúde pelo método de custeio por absorção (alocação recíproca), envolvendo coleta de dados, preenchimento da planilha de importação, geração de CSVs (DSP/PRD), validação, rateio e emissão dos relatórios gerenciais.",
        "escopo": "Da validação mensal dos centros de custo e coleta nos setores fornecedores até o fechamento da competência e envio à Diretoria/NES até o dia 20 do mês subsequente.",
        "objetivo": "Garantir regularidade, confiabilidade e padronização na apuração mensal dos custos reais hospitalares e ambulatoriais da rede SESAP/RN.",
        "has_as_is": True,
        "has_to_be": False,
        "has_pop": True,
        "status": "Validado",
        "sistema": "ApuraSUS / SCPA / Planilha NES",
        "versao": "1.0",
        "ultima_atualizacao": "2026-11-13",
        "link_fluxograma_as_is": "reports/Base de Conhecimento - Apuracao Mensal de Custos Hospitalares ApuraSUS.pdf#page=4",
        "link_fluxograma_to_be": None,
        "link_base_conhecimento": "reports/Base de Conhecimento - Apuracao Mensal de Custos Hospitalares ApuraSUS.pdf",
        "base_normativa": "Lei Complementar nº 101/2000 (art. 50, § 3º); Portaria GM/MS nº 55/2018; NBC TSP 34 (CFC, 2021); Portaria-SEI SESAP-RN nº 2.629/2023; Manuais SESAP-RN 2024.",
        "historico_versoes": [
            {
                "versao": "1.0",
                "data": "13/11/2026",
                "alteracao": "Publicação oficial da Base de Conhecimento de Apuração Mensal de Custos Hospitalares no ApuraSUS com 10 atividades, fluxograma BPMN, indicadores e riscos.",
                "motivacao": "Formalização institucional da Base de Conhecimento",
                "responsavel": "Gerência de Custos / NES-DPLAN — SESAP/RN"
            }
        ]
    },
    {
        "codigo": "CUS-003",
        "nome": "Ingestão e Visualização dos Dados no Painel de Custos Hospitalares",
        "frente": "Custos",
        "frentes_relacionadas": ["Custos", "Sistemas"],
        "unidade": "Gerência de Custos / Diretoria da Unidade / NES — SESAP/RN",
        "nivel": "Tático",
        "descricao": "Rotina proposta pela Frente de Gestão de Custos para exportação dos relatórios CSV do ApuraSUS, envio ao Painel de Custos (gateway Make, API Python/Render e banco Supabase), validação automática, cálculo de semáforos/selo de qualidade e análise gerencial.",
        "escopo": "Inicia após o fechamento da competência no ApuraSUS e abrange a validação automatizada, conciliação mensal, fechamento no painel e acompanhamento comparativo entre unidades.",
        "objetivo": "Transformar os relatórios do ApuraSUS em indicadores visuais confiáveis, auditáveis e tempestivos para deliberação das diretorias e da SESAP/RN.",
        "has_as_is": True,
        "has_to_be": True,
        "has_pop": True,
        "status": "Validado",
        "sistema": "ApuraSUS / Painel de Custos (API Python / Supabase)",
        "versao": "1.0",
        "ultima_atualizacao": "2026-11-13",
        "link_fluxograma_as_is": "reports/Base de Conhecimento - Ingestao e Visualizacao Painel de Custos Hospitalares.pdf#page=5",
        "link_fluxograma_to_be": "reports/Base de Conhecimento - Ingestao e Visualizacao Painel de Custos Hospitalares.pdf#page=5",
        "link_base_conhecimento": "reports/Base de Conhecimento - Ingestao e Visualizacao Painel de Custos Hospitalares.pdf",
        "base_normativa": "LC nº 101/2000 (art. 50, § 3º); Portaria GM/MS nº 55/2018; NBC TSP 34; Portaria-SEI SESAP-RN nº 2.629/2023; LAI nº 12.527/2011; LGPD nº 13.709/2018.",
        "historico_versoes": [
            {
                "versao": "1.0",
                "data": "13/11/2026",
                "alteracao": "Publicação oficial da Base de Conhecimento de Ingestão e Visualização no Painel de Custos Hospitalares com fluxograma BPMN, controles de conciliação e riscos.",
                "motivacao": "Formalização institucional de processo proposto com solução tecnológica",
                "responsavel": "Gerência de Custos / NES — SESAP/RN"
            }
        ]
    },

    # =========================================================================
    # FRENTE DE SISTEMAS (1 Macroprocesso oficial anexado)
    # =========================================================================
    {
        "codigo": "SIS-001",
        "nome": "Macroprocesso da Frente de Sistemas e Contratos",
        "frente": "Sistemas",
        "frentes_relacionadas": ["Sistemas"],
        "unidade": "UGTSIC / CGTES / GCON / CGC / UCI / UNIFIN / ET GAB — SESAP/RN",
        "nivel": "Estratégico",
        "descricao": "Macroprocesso de apoio em Gestão de Sistemas de Informação, Modelagem de Processos (BPM) e Inteligência de Dados, abrangendo o mapeamento de pagamento com contrato formalizado, implantação do Contratos.gov.br, integração técnica com o SEI-RN, estruturação da DPCON, estudo de produtividade e governança de acesso aos dashboards.",
        "escopo": "Da modelagem AS-IS/TO-BE dos fluxos contratuais e integração entre plataformas (SEI-RN, Contratos.gov.br e PNCP) até o desenvolvimento de dashboards via APIs e sistema de controle de acesso.",
        "objetivo": "Integrar sistemas institucionais, eliminar controles paralelos e consolidar a governança digital e analítica dos contratos da SESAP/RN.",
        "has_as_is": True,
        "has_to_be": True,
        "has_pop": True,
        "status": "Validado",
        "sistema": "SEI-RN / Contratos.gov.br / Compras.gov.br / SIPAC / Dashboards",
        "versao": "1.0",
        "ultima_atualizacao": "2026-11-20",
        "link_fluxograma_as_is": "reports/Base de Conhecimento - Macroprocesso Frente de Sistemas e Contratos.pdf#page=3",
        "link_fluxograma_to_be": "reports/Base de Conhecimento - Macroprocesso Frente de Sistemas e Contratos.pdf#page=3",
        "link_base_conhecimento": "reports/Base de Conhecimento - Macroprocesso Frente de Sistemas e Contratos.pdf",
        "base_normativa": "Lei Federal nº 14.133/2021; Lei Complementar nº 101/2000.",
        "historico_versoes": [
            {
                "versao": "1.0",
                "data": "20/11/2026",
                "alteracao": "Publicação oficial da Base de Conhecimento do Macroprocesso da Frente de Sistemas e Contratos com fluxograma BPMN de pagamento contratual, 8 macroatividades, indicadores e riscos.",
                "motivacao": "Formalização institucional da Base de Conhecimento",
                "responsavel": "UGTSIC / GCON / CGC — SESAP/RN"
            }
        ]
    },

    # =========================================================================
    # FRENTE DE TERCEIRIZADOS (Exceção mantida com mapeamento Bizagi preservado)
    # =========================================================================
    {
        "codigo": "TER-001",
        "nome": "Pagamento e Fiscalização de Mão de Obra Terceirizada",
        "frente": "Terceirizados",
        "frentes_relacionadas": ["Terceirizados"],
        "unidade": "Comissão de Gerenciamento de Contratos (CGC / DPCON) / CORSA — SESAP/RN",
        "nivel": "Operacional",
        "descricao": "Mapeamento completo do fluxo de fiscalização, conferência de folhas de ponto, verificação de encargos trabalhistas e pagamento de contratos de mão de obra terceirizada nas unidades da SESAP/RN.",
        "escopo": "Da entrega da nota fiscal, certidões e folhas de ponto pela empresa contratada até o atesto técnico, apuração de glosas e encaminhamento para liquidação financeira.",
        "objetivo": "Garantir rastreabilidade, padronização e segurança jurídica na conferência documental e no pagamento de serviços terceirizados.",
        "has_as_is": True,
        "has_to_be": True,
        "has_pop": False,
        "status": "Em documentação",
        "sistema": "SEI / SIPAC / Bot Planilhas / Extrator Universal",
        "versao": "2.0",
        "ultima_atualizacao": "2026-04",
        "link_fluxograma_as_is": "https://pipolo-lab.github.io/Fluxograma-de-Tercerizados/#list/",
        "link_fluxograma_to_be": "https://pipolo-lab.github.io/Fluxograma-de-Tercerizados/#list/",
        "link_base_conhecimento": None,
        "base_normativa": "Lei Federal nº 14.133/2021; Portaria-SEI SESAP nº 3514/2022; Súmula TST nº 331.",
        "historico_versoes": [
            {
                "versao": "1.0",
                "data": "09/2024",
                "alteracao": "Mapeamento inicial AS IS do fluxo de pagamento e conferência de folhas de ponto de mão de obra terceirizada.",
                "motivacao": "Estruturação inicial do processo na fase estratégica",
                "responsavel": "CGC / CORSA — SESAP/RN"
            },
            {
                "versao": "2.0",
                "data": "04/2026",
                "alteracao": "Incorporação das soluções de automação (Bot Planilhas e Extrator Universal) e padronização da conferência de folhas de ponto.",
                "motivacao": "Inclusão de ferramenta de automação e redesenho do processo",
                "responsavel": "CGC / DPCON — SESAP/RN"
            }
        ]
    }
]

# 2. MODELOS DE DOCUMENTOS (ABA 1 DE GESTÃO POR PROCESSOS)
modelos_documentos = [
    {
        "id": "MOD-001",
        "titulo": "Modelo de Documentação de Processos (Layout Institucional)",
        "descricao": "Template oficial diagramado com a identidade visual da SESAP/UFRN para estruturação de processos, papéis, insumos e saídas.",
        "tipo": "Template Visual",
        "icone": "fa-palette",
        "link": "https://www.canva.com/design/DAHaJs7gD6k/Xh4xGpdHKU0pdWvf2s-EuA/edit",
        "download": None
    },
    {
        "id": "MOD-002",
        "titulo": "Modelo Padrão de Manual de Processo",
        "descricao": "Estrutura descritiva para documentação detalhada de processos complexos, papéis dos agentes públicos e pontos de decisão.",
        "tipo": "Manual Padrão",
        "icone": "fa-book-open",
        "link": "https://www.canva.com/design/DAHaJs7gD6k/Xh4xGpdHKU0pdWvf2s-EuA/edit",
        "download": None
    },
    {
        "id": "MOD-003",
        "titulo": "Modelo de Procedimento Operacional Padrão (POP)",
        "descricao": "Roteiro padronizado com instruções operacionais sequenciais, checklists de execução e parâmetros de conformidade.",
        "tipo": "Procedimento Padrão",
        "icone": "fa-list-check",
        "link": "https://www.canva.com/design/DAHaJs7gD6k/Xh4xGpdHKU0pdWvf2s-EuA/edit",
        "download": None
    },
    {
        "id": "MOD-004",
        "titulo": "Modelo de Ficha de Caracterização de Processo",
        "descricao": "Instrumento sintético para definição de objetivos, donos do processo, fornecedores, entradas, saídas e clientes internos.",
        "tipo": "Ficha Técnica",
        "icone": "fa-id-card",
        "link": "https://www.canva.com/design/DAHaJs7gD6k/Xh4xGpdHKU0pdWvf2s-EuA/edit",
        "download": None
    },
    {
        "id": "MOD-005",
        "titulo": "Modelo de Matriz de Indicadores de Desempenho",
        "descricao": "Planilha paramétrica para definição de métricas de processo, metas, fórmulas de cálculo, periodicidade e fontes de dados.",
        "tipo": "Matriz de Indicadores",
        "icone": "fa-chart-line",
        "link": "https://www.canva.com/design/DAHaJs7gD6k/Xh4xGpdHKU0pdWvf2s-EuA/edit",
        "download": None
    },
    {
        "id": "MOD-006",
        "titulo": "Modelo de Matriz de Riscos e Controles Internos",
        "descricao": "Matriz institucional para identificação de eventos de risco, análise de causas, impactos e ações de controle preventivo.",
        "tipo": "Matriz de Riscos",
        "icone": "fa-shield-halved",
        "link": "https://www.canva.com/design/DAHaJs7gD6k/Xh4xGpdHKU0pdWvf2s-EuA/edit",
        "download": None
    },
    {
        "id": "MOD-007",
        "titulo": "Documento Único Consolidado de Gestão de Riscos",
        "descricao": "Consolidação institucional de todos os riscos mapeados, controles existentes e ações de tratamento das frentes do Projeto DIMP.",
        "tipo": "Documento Consolidado",
        "icone": "fa-file-shield",
        "link": "reports/Documento-Consolidado-Gestao-de-Riscos-DIMP-SESAP.html",
        "download": "reports/Documento-Consolidado-Gestao-de-Riscos-DIMP-SESAP.html"
    }
]

# 3. BASES DE CONHECIMENTO OFICIAIS DA SESAP/RN (ABA 2 DE GESTÃO POR PROCESSOS — 9 DOCUMENTOS ANEXOS EM REPORTS/)
pops_manuais = [
    {
        "id": "BC-001",
        "titulo": "Base de Conhecimento — Macroprocesso de Processos Licitatórios (SESAP/RN)",
        "frente": "Compras",
        "tipo": "Base de Conhecimento",
        "descricao": "Documentação completa (v1.0 · 19/11/2026) abrangendo Credenciamento, Pregão Eletrônico, Inexigibilidade e Dispensa de Licitação, com agentes, base legal, indicadores, riscos e fluxogramas.",
        "link": "reports/Base de Conhecimento - Macroprocesso de Processos Licitatorios SESAP-RN.pdf",
        "download": "reports/Base de Conhecimento - Macroprocesso de Processos Licitatorios SESAP-RN.pdf"
    },
    {
        "id": "BC-002",
        "titulo": "Base de Conhecimento — Planejamento e Gestão do Plano de Contratações Anual (PCA)",
        "frente": "Compras",
        "tipo": "Base de Conhecimento",
        "descricao": "Macroprocesso (v1.0 · 08/2026) que reúne as fases de planejamento, monitoramento e consolidação das demandas de contratação da Central de Compras/COADI.",
        "link": "reports/Base de Conhecimento - Planejamento e Gestao do PCA.pdf",
        "download": "reports/Base de Conhecimento - Planejamento e Gestao do PCA.pdf"
    },
    {
        "id": "BC-003",
        "titulo": "Base de Conhecimento — Fase de Planejamento do Plano de Contratações Anual (PCA)",
        "frente": "Compras",
        "tipo": "Base de Conhecimento",
        "descricao": "Subprocesso detalhado (v1.0 · 08/2026) de levantamento, cadastro de DFDs no PNCP, priorização, compatibilidade orçamentária, aprovação e publicação do PCA.",
        "link": "reports/Base de Conhecimento - Fase de Planejamento do PCA.pdf",
        "download": "reports/Base de Conhecimento - Fase de Planejamento do PCA.pdf"
    },
    {
        "id": "BC-004",
        "titulo": "Base de Conhecimento — Monitoramento do Plano de Contratações Anual (PCA)",
        "frente": "Compras",
        "tipo": "Base de Conhecimento",
        "descricao": "Subprocesso (v1.0 · 08/2026) de extração de dados do PNCP, calendário de compras, preenchimento de status por área técnica e atualização do dashboard de monitoramento.",
        "link": "reports/Base de Conhecimento - Monitoramento do PCA.pdf",
        "download": "reports/Base de Conhecimento - Monitoramento do PCA.pdf"
    },
    {
        "id": "BC-005",
        "titulo": "Base de Conhecimento — Macroprocesso de Aquisição de Materiais (SESAP/RN)",
        "frente": "Aquisições",
        "tipo": "Base de Conhecimento",
        "descricao": "Documentação consolidada (v1.0 · 19/11/2026) dos quatro subprocessos de suprimentos: Gêneros Alimentícios, Bens Permanentes, Materiais de Consumo e OPME.",
        "link": "reports/Base de Conhecimento - Macroprocesso de Aquisicao de Materiais SESAP-RN.pdf",
        "download": "reports/Base de Conhecimento - Macroprocesso de Aquisicao de Materiais SESAP-RN.pdf"
    },
    {
        "id": "BC-006",
        "titulo": "Base de Conhecimento — Adesão e Parametrização Inicial da Unidade ao PNGC/ApuraSUS",
        "frente": "Custos",
        "tipo": "Base de Conhecimento",
        "descricao": "Documentação (v1.0 · 13/11/2026) para adesão formal da unidade ao PNGC, liberação de acesso SCPA/ApuraSUS e parametrização de centros de custo, itens e rateios.",
        "link": "reports/Base de Conhecimento - Adesao e Parametrizacao Inicial PNGC ApuraSUS.pdf",
        "download": "reports/Base de Conhecimento - Adesao e Parametrizacao Inicial PNGC ApuraSUS.pdf"
    },
    {
        "id": "BC-007",
        "titulo": "Base de Conhecimento — Apuração Mensal de Custos Hospitalares no ApuraSUS",
        "frente": "Custos",
        "tipo": "Base de Conhecimento",
        "descricao": "Rotina mensal (v1.0 · 13/11/2026) de apuração de custos por absorção (alocação recíproca), geração de arquivos DSP/PRD e emissão de relatórios até o dia 20.",
        "link": "reports/Base de Conhecimento - Apuracao Mensal de Custos Hospitalares ApuraSUS.pdf",
        "download": "reports/Base de Conhecimento - Apuracao Mensal de Custos Hospitalares ApuraSUS.pdf"
    },
    {
        "id": "BC-008",
        "titulo": "Base de Conhecimento — Ingestão e Visualização dos Dados no Painel de Custos Hospitalares",
        "frente": "Custos",
        "tipo": "Base de Conhecimento",
        "descricao": "Processo tecnológico (v1.0 · 13/11/2026) de envio dos CSVs do ApuraSUS ao Painel de Custos (gateway, API Python e Supabase) com validação, conciliação e selo de qualidade.",
        "link": "reports/Base de Conhecimento - Ingestao e Visualizacao Painel de Custos Hospitalares.pdf",
        "download": "reports/Base de Conhecimento - Ingestao e Visualizacao Painel de Custos Hospitalares.pdf"
    },
    {
        "id": "BC-009",
        "titulo": "Base de Conhecimento — Macroprocesso da Frente de Sistemas e Contratos",
        "frente": "Sistemas",
        "tipo": "Base de Conhecimento",
        "descricao": "Documentação oficial (v1.0 · 20/11/2026) integrando mapeamento de pagamento contratual, implantação Contratos.gov.br–SEI, DPCON, estudo de produtividade e dashboards.",
        "link": "reports/Base de Conhecimento - Macroprocesso Frente de Sistemas e Contratos.pdf",
        "download": "reports/Base de Conhecimento - Macroprocesso Frente de Sistemas e Contratos.pdf"
    }
]

# 4. DOCUMENTOS E RELATÓRIOS DO PROJETO
documentos = [
    {
        "id": "DOC-001",
        "titulo": "Relatório Parcial DIMP – SESAP/RN (Nov/2025 – Abr/2026)",
        "categoria": "Relatórios Técnicos",
        "periodo": "Nov/2025 – Abr/2026",
        "versao": "3.0",
        "arquivo": "reports/Relatorio Parcial DIMP SESAP (Nov 2025 - Abr 2026).pdf",
        "descricao": "Documento técnico consolidado de 67 páginas detalhando os avanços nas 6 frentes prioritárias (Terceirizados, Custos, Aquisições, Sistemas, Manutenção e Central de Compras), minutas de manutenção com PCM/SLA, automação com RPAs, modelagem BPMN do PCA e governança corporativa.",
        "paginas": "67 páginas",
        "destaque": True
    },
    {
        "id": "DOC-002",
        "titulo": "Resumo Executivo — Relatório Parcial DIMP/SESAP-RN (Nov/2025 – Abr/2026)",
        "categoria": "Resumos Executivos",
        "periodo": "Nov/2025 – Abr/2026",
        "versao": "3.0",
        "arquivo": "reports/Resumo Executivo - Relatorio Parcial DIMP SESAP (Nov 2025 - Abr 2026).pdf",
        "descricao": "Síntese dos principais resultados da fase tática: automações que reduziram em mais de 98% o tempo de tratamento documental de terceirizados, proposta de implantação do Contratos.gov/SEI, minuta de manutenção com PCM e método multicritério FITradeoff na Central de Compras.",
        "paginas": "2 páginas",
        "destaque": True
    },
    {
        "id": "DOC-003",
        "titulo": "Relatório Parcial — Etapa 2: Nível Tático (Jun/2025 – Out/2025)",
        "categoria": "Relatórios Técnicos",
        "periodo": "Jun/2025 – Out/2025",
        "versao": "2.0",
        "arquivo": "reports/Relatório Parcial Projeto DIMP SESAP  etapa 2.pdf",
        "descricao": "Documento completo com 100 páginas de detalhamento operacional: conferência de folhas de ponto (p. 14-36), automação de inventário com RPA/BI (p. 52-56), gestão digital de contratos e sistemas (p. 60-66), engenharia de manutenção hospitalar e minutas padrão (p. 67-84, 98-100) e compras públicas.",
        "paginas": "100 páginas",
        "destaque": True
    },
    {
        "id": "DOC-004",
        "titulo": "Resumo Executivo — Relatório Parcial DIMP/SESAP-RN (Jun/2025 – Out/2025)",
        "categoria": "Resumos Executivos",
        "periodo": "Jun/2025 – Out/2025",
        "versao": "2.0",
        "arquivo": "reports/Resumo Executivo - Relatorio Parcial DIMP SESAP (Jun 2025 - Out 2025).pdf",
        "descricao": "Síntese executiva da segunda etapa do projeto: diagnósticos em frentes críticas, modelagem AS IS, automação da conferência de folhas de ponto de terceirizados (-37,5% no tempo), estruturação de RPA no SIPAC, sistemas e diretrizes para a nova Central de Compras.",
        "paginas": "5 páginas",
        "destaque": True
    },
    {
        "id": "DOC-005",
        "titulo": "Relatório Parcial — Etapa 1: Nível Estratégico (Nov/2024 – Mai/2025)",
        "categoria": "Relatórios Técnicos",
        "periodo": "Nov/2024 – Mai/2025",
        "versao": "1.0",
        "arquivo": "reports/Relatório Parcial Projeto DIMP SESAP.pdf",
        "descricao": "Diagnóstico organizacional aprofundado, mapeamento preliminar das áreas estratégicas da SESAP e diretrizes gerais de modernização por processos.",
        "paginas": "62 páginas",
        "destaque": False
    },
    {
        "id": "DOC-006",
        "titulo": "Resumo Executivo — Relatório DIMP SESAP Etapa 1",
        "categoria": "Resumos Executivos",
        "periodo": "Nov/2024 – Mai/2025",
        "versao": "1.0",
        "arquivo": "reports/Resumo Executivo Relatório DIMP SESAP.pdf",
        "descricao": "Síntese executiva condensada dos principais achados, oportunidades de modernização e roteiro de implementação para a alta gestão da Secretaria.",
        "paginas": "6 páginas",
        "destaque": False
    }
]

# 5. CAPACITAÇÕES E MATERIAIS DE APOIO
capacitacoes = [
    {
        "id": "CAP-001",
        "titulo": "Fundamentos de Gestão por Processos e Notação BPMN 2.0",
        "categoria": "BPM e Modelagem",
        "carga_horaria": "20 horas",
        "publico": "Servidores, Gestores e Bolsistas",
        "descricao": "Conceitos de arquitetura de processos, identificação de gargalos, ciclo AS IS e TO BE, eventos, atividades e regras da notação BPMN 2.0.",
        "material": "Apostila e Apresentações DIMP",
        "link": "#"
    },
    {
        "id": "CAP-002",
        "titulo": "Capacitação no Sistema Contratos.gov.br e Atuação de Fiscais",
        "categoria": "Sistemas Institucionais",
        "carga_horaria": "16 horas",
        "publico": "Fiscais e Gestores de Contratos da SESAP",
        "descricao": "Guia prático para registro de atestos, inclusão de notas fiscais, controle de garantias e monitoramento de saldo empenhado na plataforma federal.",
        "material": "Manual do Fiscal e Vídeos Tutoriais",
        "link": "#"
    },
    {
        "id": "CAP-003",
        "titulo": "Metodologia do Ciclo PDCA e Melhoria Contínua na Saúde",
        "categoria": "Melhoria Contínua",
        "carga_horaria": "12 horas",
        "publico": "Equipes Técnicas e Administrativas",
        "descricao": "Aplicação do método Plan-Do-Check-Act para solução estruturada de problemas, padronização de rotinas e acompanhamento de planos de ação.",
        "material": "Guia Metodológico PDCA",
        "link": "#"
    },
    {
        "id": "CAP-004",
        "titulo": "Gestão e Fiscalização de Contratos de Terceirização e Folhas de Ponto",
        "categoria": "Contratos e Finanças",
        "carga_horaria": "16 horas",
        "publico": "Fiscais Administrativos e Chefias de Setor",
        "descricao": "Instrução técnica sobre direitos trabalhistas, encargos sociais, conferência de escalas e critérios para aplicação legal de glosas.",
        "material": "Cartilha do Fiscal de Terceirizados",
        "link": "#"
    },
    {
        "id": "CAP-005",
        "titulo": "Boas Práticas de Almoxarifado, Rastreabilidade e Gestão de Estoques",
        "categoria": "Suprimentos e Logística",
        "carga_horaria": "16 horas",
        "publico": "Almoxarifes e Farmacêuticos",
        "descricao": "Controle físico de insumos hospitalares, quarentena, acondicionamento de medicamentos termolábeis e uso do painel de Business Intelligence.",
        "material": "Manual de Procedimentos de Almoxarifado",
        "link": "#"
    }
]

# 6. ENRIQUECIMENTO DE MONITORAMENTO E HISTÓRICO DE VERSÕES PARA TODOS OS PROCESSOS (CICLO BIENAL DE 2 ANOS)
def format_br_date(date_str, add_years=0):
    """Converte 'YYYY-MM-DD' em 'DD/MM/YYYY' ou 'YYYY-MM' em 'MM/YYYY', somando anos."""
    if not date_str or '-' not in date_str:
        return "A confirmar"
    parts = date_str.split('-')
    year = int(parts[0]) + add_years
    month = parts[1].zfill(2)
    if len(parts) >= 3:
        day = parts[2].zfill(2)
        return f"{day}/{month}/{year}"
    return f"{month}/{year}"

criterios_revisao_por_frente = {
    "Compras": "Revisão ordinária bienal (2 anos) ou extraordinária por alteração na Lei nº 14.133/2021, atualização do PCA/PNCP, mudança hierárquica na Central de Compras ou integração com Compras.gov.br.",
    "Aquisições": "Revisão ordinária bienal (2 anos) ou extraordinária por mudança no fluxo logístico da CAS, inclusão/exclusão de automações RPA/BI no SIPAC ou reestruturação das unidades hospitalares.",
    "Manutenção": "Revisão ordinária bienal (2 anos) ou extraordinária por implantação da minuta contratual padrão (PCM/SLA/IMR), atualização de normas técnicas de engenharia clínica ou mudança de sistema CMMS.",
    "Terceirizados": "Revisão ordinária bienal (2 anos) ou extraordinária por atualização de ferramentas de automação (Bot Planilhas / Extrator Universal), alterações trabalhistas ou reestruturação da CGC/DPCON.",
    "Custos": "Revisão ordinária bienal (2 anos) ou extraordinária por inclusão de novos módulos do ApuraSUS, alterações orçamentárias/contábeis ou redefinição de centros de custo na SESAP.",
    "Sistemas": "Revisão ordinária bienal (2 anos) ou extraordinária por integração entre sistemas (Contratos.gov.br, SEI, SIPAC), alteração de perfis de acesso ou atualização na estrutura de governança da TI."
}

for p in processos:
    dt = p.get("ultima_atualizacao", "2026-11")
    data_atual_br = format_br_date(dt, add_years=0)
    proxima_atual_br = format_br_date(dt, add_years=2)
    frente = p.get("frente", "Compras")
    unidade = p.get("unidade", "Unidade Administrativa SESAP/RN")

    p["data_atualizacao_br"] = data_atual_br
    p["proxima_atualizacao"] = proxima_atual_br
    p["periodicidade_revisao"] = "Bienal (a cada 2 anos)"
    p["criterio_revisao"] = criterios_revisao_por_frente.get(
        frente,
        "Revisão ordinária a cada 2 anos ou extraordinária por mudança na estrutura hierárquica, alteração do processo, inclusão/exclusão de ferramenta ou ponto crítico de revisão."
    )

    if not p.get("historico_versoes"):
        p["historico_versoes"] = [
            {
                "versao": str(p.get("versao", "1.0")),
                "data": data_atual_br,
                "alteracao": "Emissão inicial da Base de Conhecimento e fluxograma mapeado.",
                "motivacao": "Formalização institucional no Repositório DIMP",
                "responsavel": unidade
            }
        ]

# 7. CRONOGRAMA E PLANO DE TRABALHO DE IMPLEMENTAÇÃO DAS MELHORIAS
cronograma_melhorias = [
    {
        "id": "MEL-001",
        "frente": "Terceirizados",
        "acao": "Implantação e disseminação do Bot Planilhas e Extrator Universal na conferência de folhas de ponto",
        "objetivo": "Reduzir em >98% o tempo de tratamento documental e padronizar o atesto mensal dos contratos de terceirização (R$ 115 mi/ano).",
        "etapa": "Fase Tática — Automação e Padronização",
        "prazo": "Nov/2025 – Out/2026",
        "responsavel": "CGC / DPCON / Fiscais de Contrato",
        "status": "Em andamento"
    },
    {
        "id": "MEL-002",
        "frente": "Aquisições",
        "acao": "Cadastramento estrutural de setores ocultos no SIPAC e concessão de perfis operacionais",
        "objetivo": "Regularizar o cadastro estrutural das 56 unidades de saúde e eliminar o Efeito Casca no módulo Almoxarifado.",
        "etapa": "Eixo 1 — Estabilização Sistêmica",
        "prazo": "Mai/2026 – Jun/2026",
        "responsavel": "CAS / TI / Equipe DIMP",
        "status": "Em andamento"
    },
    {
        "id": "MEL-003",
        "frente": "Aquisições",
        "acao": "Saneamento do backlog de entrada (687 notas fiscais) e monitoramento quinzenal por RPA Certifica-Nota",
        "objetivo": "Reduzir o tempo médio de espera das notas pendentes para menos de 30 dias e manter o ciclo de consolidação em até 15 minutos.",
        "etapa": "Eixo 1 e 2 — Saneamento e Sustentabilidade",
        "prazo": "Mai/2026 – Out/2026",
        "responsavel": "CAS / Fiscais de Unidade / Automação",
        "status": "Em andamento"
    },
    {
        "id": "MEL-004",
        "frente": "Aquisições",
        "acao": "Homologação do Grau de Utilização do SIPAC e expansão do Dashboard Andon georreferenciado",
        "objetivo": "Institucionalizar o indicador oficial de maturidade da CAS com alertas automáticos de desvios de backlog.",
        "etapa": "Eixo 3 — Inteligência de Processos",
        "prazo": "Jul/2026 – Out/2026",
        "responsavel": "Gestão CAS / TI / Equipe DIMP",
        "status": "Planejado"
    },
    {
        "id": "MEL-005",
        "frente": "Sistemas",
        "acao": "Conclusão da integração Contratos.gov.br – SEI e capacitação dos fiscais e gestores",
        "objetivo": "Permitir importação direta de documentos do SEI para o Contratos.gov.br, eliminando retrabalho e ampliando a base além dos 47 contratos iniciais.",
        "etapa": "Fase Tática — Integração Sistêmica",
        "prazo": "Jan/2026 – Out/2026",
        "responsavel": "COTIC / UGTSIC / CTI / DPCON",
        "status": "Em andamento"
    },
    {
        "id": "MEL-006",
        "frente": "Sistemas",
        "acao": "Estruturação física e organizacional da Unidade de Gestão de Contratos (DPCON) e modelo de bonificação de fiscais",
        "objetivo": "Consolidar o layout aprovado (Opção 2 — 10º andar) e definir critérios jurídicos para pontuação de produtividade dos fiscais.",
        "etapa": "Fase Tática — Governança Contratual",
        "prazo": "Fev/2026 – Out/2026",
        "responsavel": "Gabinete / COADI / Assessoria Jurídica",
        "status": "Em andamento"
    },
    {
        "id": "MEL-007",
        "frente": "Manutenção",
        "acao": "Implantação piloto da Minuta Contratual Padrão (PCM, SLA, KPI e IMR) no Hemonorte",
        "objetivo": "Validar o modelo de pagamento vinculado a desempenho e níveis de serviço em ambiente real para replicação nas demais unidades.",
        "etapa": "Fase Tática — Piloto de Manutenção",
        "prazo": "Mai/2026 – Out/2026",
        "responsavel": "Engenharia Clínica / Hemonorte / Fiscais",
        "status": "Planejado"
    },
    {
        "id": "MEL-008",
        "frente": "Compras",
        "acao": "Integração PNCP – Compras.gov.br (alternativa priorizada via método multicritério FITradeoff)",
        "objetivo": "Reduzir preenchimentos manuais e planilhas intermediárias no acompanhamento do Plano de Contratações Anual (PCA).",
        "etapa": "Fase Tática — Modernização da Central de Compras",
        "prazo": "Mai/2026 – Out/2026",
        "responsavel": "Central de Compras / TI SESAP",
        "status": "Planejado"
    },
    {
        "id": "MEL-009",
        "frente": "Compras",
        "acao": "Formalização da rotina de governança do PCA (reuniões operacionais, táticas e estratégicas)",
        "objetivo": "Instituir acompanhamento quinzenal/mensal/bimestral com ata formal de encaminhamentos apoiada pelo Dashboard PCA.",
        "etapa": "Fase Tática — Governança do PCA",
        "prazo": "Mai/2026 – Out/2026",
        "responsavel": "Central de Compras / Áreas Demandantes",
        "status": "Em andamento"
    },
    {
        "id": "MEL-010",
        "frente": "Custos",
        "acao": "Regularização de credenciais no ApuraSUS e construção de dashboards gerenciais de custos",
        "objetivo": "Extrair indicadores confiáveis de custos hospitalares e ambulatoriais para subsidiar a alocação orçamentária da Secretaria Adjunta.",
        "etapa": "Fase Tática — Gestão de Custos",
        "prazo": "Mar/2026 – Out/2026",
        "responsavel": "Núcleo de Economia da Saúde / Secretaria Adjunta",
        "status": "Em andamento"
    }
]

# 8. RELAÇÃO COM OS INDICADORES CRÍTICOS E PAINEL DE MONITORAMENTO (EVIDENCIADO DOS DASHBOARDS)
indicadores_criticos = [
    {
        "codigo": "IND-001",
        "nome": "Tempo de Ciclo de Consolidação das Notas Fiscais (RPA Certifica-Nota)",
        "frente": "Aquisições",
        "valor_evidenciado": "9 min (–98%)",
        "meta": "< 15 minutos",
        "criterio_mensuracao": "Tempo total decorrido do início da extração automatizada no SIPAC até a consolidação das 56 unidades (antes: ~480 min / 8h).",
        "periodicidade": "Quinzenal",
        "responsavel": "Coordenadoria de Aquisições e Suprimentos (CAS)",
        "painel_nome": "Dashboard de Aquisições",
        "painel_url": "https://sesapbpm.github.io/dashboard_aquisi-es_2.0_atualizado/",
        "evidencia": "Relatório Parcial Nov/2025–Abr/2026 (p. 20) · Logs RPA SIPAC",
        "destaque_painel": True
    },
    {
        "codigo": "IND-002",
        "nome": "Backlog de Entrada e Tempo de Espera de Notas Fiscais (SIPAC)",
        "frente": "Aquisições",
        "valor_evidenciado": "687 notas",
        "meta": "Espera média < 30 dias",
        "criterio_mensuracao": "Quantidade de notas fiscais pendentes de recebimento definitivo e tempo médio de espera (em dias) por unidade de saúde.",
        "periodicidade": "Quinzenal",
        "responsavel": "CAS / Fiscais de Unidade",
        "painel_nome": "Dashboard de Aquisições",
        "painel_url": "https://sesapbpm.github.io/dashboard_aquisi-es_2.0_atualizado/",
        "evidencia": "Dashboard de Gestão à Vista (Andon) · Relatório Etapa 3 (p. 20)",
        "destaque_painel": True
    },
    {
        "codigo": "IND-003",
        "nome": "Grau de Utilização do SIPAC Almoxarifado",
        "frente": "Aquisições",
        "valor_evidenciado": "56 unidades",
        "meta": "Mín. 80% ativas",
        "criterio_mensuracao": "Ponderação entre Índice de Conformidade de Recebimento (RPA Certifica-Nota) e Índice de Movimentação de Estoque (RPA Giro-Estoque).",
        "periodicidade": "Quinzenal",
        "responsavel": "Coordenadoria de Aquisições e Suprimentos (CAS)",
        "painel_nome": "Dashboard de Aquisições",
        "painel_url": "https://sesapbpm.github.io/dashboard_aquisi-es_2.0_atualizado/",
        "evidencia": "Dashboard de Aquisições · Relatório Etapa 3 (p. 23–27)",
        "destaque_painel": False
    },
    {
        "codigo": "IND-004",
        "nome": "Tempo de Conversão e Auditoria Documental de Terceirizados",
        "frente": "Terceirizados",
        "valor_evidenciado": "30 seg (>98%)",
        "meta": "≤ 1 minuto por lote",
        "criterio_mensuracao": "Tempo médio para extração de PDFs (FGTS Digital, Ticket, Pluxee, Caixa) para planilha consolidada (antes: ~40 min manuais).",
        "periodicidade": "Mensal",
        "responsavel": "Comissão de Gerenciamento de Contratos (CGC / DPCON)",
        "painel_nome": "Painel do Projeto DIMP",
        "painel_url": "https://dashprojetosesap.streamlit.app/",
        "evidencia": "Software Extrator Universal e Bot Planilhas · Relatório Etapa 3 (p. 9–12)",
        "destaque_painel": True
    },
    {
        "codigo": "IND-005",
        "nome": "Redução no Tempo de Conferência de Folhas de Ponto (Atesto)",
        "frente": "Terceirizados",
        "valor_evidenciado": "37,5% a 60%",
        "meta": "Lead Time ≤ 15 dias úteis",
        "criterio_mensuracao": "Redução percentual do tempo gasto pelos fiscais na conferência de ponto (piloto: –37,5%; ciclo VSM TO BE: de 38 para 15 dias úteis).",
        "periodicidade": "Mensal",
        "responsavel": "CGC / Fiscais de Contratos Terceirizados",
        "painel_nome": "Painel do Projeto DIMP",
        "painel_url": "https://dashprojetosesap.streamlit.app/",
        "evidencia": "VSM TO BE e Piloto de Planilha Padronizada · Relatórios Etapas 2 e 3",
        "destaque_painel": True
    },
    {
        "codigo": "IND-006",
        "nome": "Monitoramento de Contratos Ativos, Vigência e Volume Financeiro",
        "frente": "Sistemas",
        "valor_evidenciado": "R$ 115 mi/ano",
        "meta": "100% contratos rastreados",
        "criterio_mensuracao": "Acompanhamento de contratos vigentes por modalidade, aditivos, fornecedores, valores empenhados e alertas de vencimento.",
        "periodicidade": "Mensal",
        "responsavel": "Unidade de Gestão de Contratos (DPCON / COADI)",
        "painel_nome": "Dashboard de Contratos",
        "painel_url": "https://sesapbpm.github.io/DashboardContratos/",
        "evidencia": "Dashboard de Contratos SESAP · Relatório Etapa 3 (p. 10)",
        "destaque_painel": True
    },
    {
        "codigo": "IND-007",
        "nome": "Adoção e Migração de Contratos para o Contratos.gov.br",
        "frente": "Sistemas",
        "valor_evidenciado": "47 contratos",
        "meta": "≥ 90% da carteira ativa",
        "criterio_mensuracao": "Número e percentual de contratos ativos da SESAP cadastrados e geridos na plataforma Contratos.gov.br integrada ao SEI.",
        "periodicidade": "Mensal",
        "responsavel": "CTI / UGTSIC / DPCON",
        "painel_nome": "Dashboard de Contratos",
        "painel_url": "https://sesapbpm.github.io/DashboardContratos/",
        "evidencia": "Levantamento Contratos.gov.br · Relatório Etapa 3 (p. 30)",
        "destaque_painel": False
    },
    {
        "codigo": "IND-008",
        "nome": "Execução e Acompanhamento do Plano de Contratações Anual (PCA)",
        "frente": "Compras",
        "valor_evidenciado": "416 contratações",
        "meta": "≥ 85% dentro do calendário",
        "criterio_mensuracao": "Percentual de demandas planejadas no PCA/PNCP em execução ou concluídas por unidade hospitalar, categoria de item e valor estimado.",
        "periodicidade": "Mensal / Bimestral",
        "responsavel": "Central de Compras / Áreas Demandantes",
        "painel_nome": "Dashboard Central de Compras (PCA)",
        "painel_url": "https://sesapbpm.github.io/pca-sesap-dashboard/",
        "evidencia": "Dashboard Analítico PCA/PNCP · Relatório Etapa 3 (p. 58)",
        "destaque_painel": True
    },
    {
        "codigo": "IND-009",
        "nome": "Disponibilidade de Ativos e Tempo Médio de Reparo (MTTR / SLA)",
        "frente": "Manutenção",
        "valor_evidenciado": "SLA & IMR",
        "meta": "Disponibilidade ≥ 95%",
        "criterio_mensuracao": "Cálculo de MTTR, MTBF, cumprimento do Plano Mestre de Manutenção (PMM) e conformidade de Ordens de Serviço vinculadas ao IMR.",
        "periodicidade": "Mensal",
        "responsavel": "Engenharia Clínica / Fiscal Técnico (Hemonorte)",
        "painel_nome": "Painel do Projeto DIMP",
        "painel_url": "https://dashprojetosesap.streamlit.app/",
        "evidencia": "Minuta Contratual Padrão PCM (Cláusulas 7ª a 10ª) · Relatório Etapa 3 (p. 38–40)",
        "destaque_painel": False
    },
    {
        "codigo": "IND-010",
        "nome": "Apuração de Custos Hospitalares e Ambulatoriais (ApuraSUS)",
        "frente": "Custos",
        "valor_evidenciado": "Em estruturação",
        "meta": "100% unidades mapeadas",
        "criterio_mensuracao": "Consolidação dos custos reais por centro de custo e serviço prestado na rede estadual com base nos dados oficiais do ApuraSUS.",
        "periodicidade": "Trimestral",
        "responsavel": "Núcleo de Economia da Saúde / Secretaria Adjunta",
        "painel_nome": "Painel do Projeto DIMP",
        "painel_url": "https://dashprojetosesap.streamlit.app/",
        "evidencia": "Relatório Parcial Nov/2025–Abr/2026 (Seção 2.3 — p. 13–15)",
        "destaque_painel": False
    }
]

# Gravar arquivos JSON
with open('dados/processos.json', 'w', encoding='utf-8') as f:
    json.dump(processos, f, ensure_ascii=False, indent=2)

with open('dados/modelos.json', 'w', encoding='utf-8') as f:
    json.dump(modelos_documentos, f, ensure_ascii=False, indent=2)

with open('dados/pops_manuais.json', 'w', encoding='utf-8') as f:
    json.dump(pops_manuais, f, ensure_ascii=False, indent=2)

with open('dados/documentos.json', 'w', encoding='utf-8') as f:
    json.dump(documentos, f, ensure_ascii=False, indent=2)

with open('dados/capacitacoes.json', 'w', encoding='utf-8') as f:
    json.dump(capacitacoes, f, ensure_ascii=False, indent=2)

with open('dados/cronograma_melhorias.json', 'w', encoding='utf-8') as f:
    json.dump(cronograma_melhorias, f, ensure_ascii=False, indent=2)

with open('dados/indicadores_criticos.json', 'w', encoding='utf-8') as f:
    json.dump(indicadores_criticos, f, ensure_ascii=False, indent=2)

# Objeto global consolidado para suporte offline e GitHub Pages
dados_portal = {
    "processos": processos,
    "modelos": modelos_documentos,
    "pops_manuais": pops_manuais,
    "documentos": documentos,
    "capacitacoes": capacitacoes,
    "cronograma_melhorias": cronograma_melhorias,
    "indicadores_criticos": indicadores_criticos
}

js_content = "/**\n * Base de Dados Institucional do Portal BPM SESAP/RN\n * Carregada globalmente para suporte offline e GitHub Pages\n */\nwindow.DIMP_DATA = " + json.dumps(dados_portal, ensure_ascii=False, indent=2) + ";\n"

with open('js/dados-portal.js', 'w', encoding='utf-8') as f:
    f.write(js_content)

print(f"Sucesso! Compilados {len(processos)} processos (com Base de Conhecimento pronta + Terceirizados), {len(modelos_documentos)} modelos, {len(pops_manuais)} Bases de Conhecimento oficiais, {len(documentos)} relatórios, {len(cronograma_melhorias)} ações de melhoria e {len(indicadores_criticos)} indicadores críticos.")
