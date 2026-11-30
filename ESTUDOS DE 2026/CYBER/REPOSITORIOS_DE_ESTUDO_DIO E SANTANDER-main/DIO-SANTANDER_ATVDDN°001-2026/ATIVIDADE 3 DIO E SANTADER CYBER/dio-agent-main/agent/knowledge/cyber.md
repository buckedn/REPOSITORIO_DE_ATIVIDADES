# 🛡️ Manual Completo de Cibersegurança
## Guia teórico de conhecimentos, conceitos e competências — do básico ao avançado

> **Finalidade:** servir como material de referência e roteiro de aprendizagem em cibersegurança.  
> **Formato:** conteúdo teórico, sem laboratórios, exercícios práticos, comandos ou atividades de execução.  
> **Abordagem:** segurança defensiva, ética, proteção de sistemas, gestão de riscos e compreensão técnica.

---

# Sumário

1. [Introdução à cibersegurança](#1-introdução-à-cibersegurança)
2. [Princípios fundamentais da segurança](#2-princípios-fundamentais-da-segurança)
3. [Ativos, ameaças, vulnerabilidades e riscos](#3-ativos-ameaças-vulnerabilidades-e-riscos)
4. [Fundamentos de computadores e sistemas operacionais](#4-fundamentos-de-computadores-e-sistemas-operacionais)
5. [Linux e arquitetura de sistemas](#5-linux-e-arquitetura-de-sistemas)
6. [Redes de computadores](#6-redes-de-computadores)
7. [Protocolos e serviços de rede](#7-protocolos-e-serviços-de-rede)
8. [Segurança de redes](#8-segurança-de-redes)
9. [Programação aplicada à segurança](#9-programação-aplicada-à-segurança)
10. [Python em cibersegurança](#10-python-em-cibersegurança)
11. [Linguagem C e segurança de baixo nível](#11-linguagem-c-e-segurança-de-baixo-nível)
12. [Criptografia](#12-criptografia)
13. [Identidade, autenticação e autorização](#13-identidade-autenticação-e-autorização)
14. [Segurança de aplicações web](#14-segurança-de-aplicações-web)
15. [Vulnerabilidades e gestão de correções](#15-vulnerabilidades-e-gestão-de-correções)
16. [Malware e ameaças digitais](#16-malware-e-ameaças-digitais)
17. [Engenharia social e segurança humana](#17-engenharia-social-e-segurança-humana)
18. [Monitoramento e detecção](#18-monitoramento-e-detecção)
19. [Resposta a incidentes](#19-resposta-a-incidentes)
20. [Forense digital](#20-forense-digital)
21. [Segurança em nuvem](#21-segurança-em-nuvem)
22. [Containers, virtualização e DevSecOps](#22-containers-virtualização-e-devsecops)
23. [Governança, riscos e conformidade](#23-governança-riscos-e-conformidade)
24. [Privacidade e LGPD](#24-privacidade-e-lgpd)
25. [Arquitetura de segurança](#25-arquitetura-de-segurança)
26. [Continuidade de negócios e recuperação](#26-continuidade-de-negócios-e-recuperação)
27. [Ética, legislação e responsabilidade profissional](#27-ética-legislação-e-responsabilidade-profissional)
28. [Carreiras em cibersegurança](#28-carreiras-em-cibersegurança)
29. [Glossário](#29-glossário)
30. [Trilha de evolução do conhecimento](#30-trilha-de-evolução-do-conhecimento)

---

# 1. Introdução à cibersegurança

## 1.1 O que é cibersegurança?

Cibersegurança é o conjunto de conhecimentos, processos, tecnologias e medidas utilizados para proteger computadores, redes, aplicações, serviços, dispositivos e informações contra acessos não autorizados, danos, interrupções, alterações indevidas e outros riscos digitais.

Seu objetivo não é apenas impedir ataques. Também envolve reduzir riscos, identificar comportamentos anormais, responder a incidentes, recuperar serviços e preservar a confiança nos sistemas.

A cibersegurança é uma área multidisciplinar. Ela reúne conhecimentos de:

- Computação e arquitetura de computadores;
- Sistemas operacionais;
- Redes e telecomunicações;
- Programação e engenharia de software;
- Criptografia e matemática;
- Administração de sistemas;
- Gestão de riscos;
- Auditoria e conformidade;
- Privacidade e legislação;
- Comunicação e comportamento humano.

## 1.2 Segurança da informação e cibersegurança

Os termos estão relacionados, mas não são idênticos.

**Segurança da informação** protege informações independentemente do formato em que estejam armazenadas ou sejam transmitidas. Isso inclui documentos impressos, conversas, arquivos digitais e registros físicos.

**Cibersegurança** concentra-se na proteção de ambientes digitais, como redes, sistemas, dispositivos, aplicações e serviços conectados.

A segurança da informação é mais abrangente; a cibersegurança é uma parte importante desse campo.

## 1.3 Objetivos de uma estratégia de segurança

Uma estratégia madura procura:

- Proteger informações e serviços essenciais;
- Diminuir a probabilidade e o impacto de incidentes;
- Garantir que apenas pessoas autorizadas tenham acesso;
- Preservar a integridade dos dados;
- Manter a disponibilidade dos sistemas;
- Identificar problemas com rapidez;
- Recuperar operações após falhas;
- Atender requisitos legais e contratuais;
- Promover uma cultura de responsabilidade digital.

## 1.4 Segurança como processo contínuo

A segurança não é um produto que se instala uma única vez. Sistemas mudam, vulnerabilidades são descobertas, pessoas entram e saem das organizações e novas ameaças surgem.

Por isso, a proteção precisa ser revisada continuamente. Uma política adequada em determinado momento pode deixar de ser suficiente quando a infraestrutura, os dados ou os riscos mudam.

---

# 2. Princípios fundamentais da segurança

## 2.1 Tríade CIA

A tríade CIA representa três objetivos centrais da segurança da informação.

### Confidencialidade

Garante que informações sejam acessadas somente por pessoas, sistemas ou processos autorizados.

Exemplos conceituais:

- Dados financeiros não devem ficar disponíveis a qualquer funcionário;
- Informações pessoais devem ser acessíveis apenas a quem precisa delas;
- Documentos sigilosos precisam de controles adequados.

### Integridade

Garante que informações permaneçam corretas, completas e protegidas contra alterações indevidas.

A integridade envolve prevenir modificações não autorizadas e permitir que alterações legítimas sejam identificadas e rastreadas.

### Disponibilidade

Garante que sistemas e informações estejam acessíveis quando necessários.

A disponibilidade depende de capacidade, manutenção, redundância, proteção contra interrupções e planejamento de recuperação.

## 2.2 Autenticidade

É a propriedade que permite verificar se uma identidade, mensagem, origem ou informação é realmente aquilo que afirma ser.

## 2.3 Não repúdio

Busca fornecer evidências confiáveis de que determinada ação ou transação ocorreu, dificultando que uma parte negue posteriormente sua participação.

## 2.4 Responsabilização e rastreabilidade

A responsabilização relaciona ações a identidades ou processos. A rastreabilidade permite reconstruir eventos por meio de registros, horários, identificadores e evidências.

## 2.5 Princípio do menor privilégio

Cada usuário, serviço ou aplicação deve possuir somente as permissões necessárias para cumprir sua função.

Esse princípio reduz o impacto de erros, comprometimentos de contas e falhas de software.

## 2.6 Defesa em profundidade

Consiste em utilizar camadas complementares de proteção. Se uma barreira falhar, outras podem continuar reduzindo o risco.

As camadas podem incluir:

- Segurança física;
- Controle de identidade;
- Proteção de endpoints;
- Segmentação de rede;
- Segurança de aplicações;
- Criptografia;
- Monitoramento;
- Backup e recuperação;
- Políticas e treinamento.

## 2.7 Zero Trust

Zero Trust, ou confiança zero, é um modelo de segurança baseado na ideia de que nenhuma solicitação deve ser considerada confiável apenas por estar dentro de uma rede corporativa.

A decisão de acesso deve considerar identidade, dispositivo, contexto, política, sensibilidade do recurso e risco. A confiança precisa ser avaliada continuamente.

## 2.8 Segurança por padrão e desde a concepção

**Secure by Default** significa que sistemas devem iniciar com configurações seguras, sem depender de ajustes posteriores para eliminar exposições desnecessárias.

**Secure by Design** significa considerar segurança desde as primeiras etapas do planejamento e desenvolvimento de um sistema.

---

# 3. Ativos, ameaças, vulnerabilidades e riscos

## 3.1 Ativos

Ativo é qualquer elemento que tenha valor para uma pessoa ou organização e que precise ser protegido.

Exemplos:

- Dados de clientes;
- Sistemas financeiros;
- Servidores;
- Computadores;
- Aplicações;
- Credenciais;
- Propriedade intelectual;
- Serviços essenciais;
- Reputação institucional.

## 3.2 Ameaças

Ameaça é uma circunstância, evento ou agente capaz de causar dano a um ativo.

As ameaças podem ser:

- Naturais, como enchentes e incêndios;
- Acidentais, como exclusão indevida de arquivos;
- Técnicas, como falhas de software;
- Humanas, como fraude ou abuso de privilégios;
- Criminosas, como extorsão digital e roubo de dados.

## 3.3 Vulnerabilidades

Vulnerabilidade é uma fraqueza que pode ser explorada ou contribuir para um incidente.

Pode existir em:

- Software desatualizado;
- Configurações incorretas;
- Processos mal definidos;
- Controles de acesso insuficientes;
- Arquiteturas frágeis;
- Falhas de treinamento;
- Dependências de terceiros.

Uma vulnerabilidade não significa automaticamente que houve invasão. Ela representa uma condição que pode aumentar o risco.

## 3.4 Risco

Risco é a possibilidade de um evento afetar objetivos, considerando sua probabilidade e suas consequências.

Uma representação simplificada é:

**Risco = Probabilidade × Impacto**

Essa expressão ajuda a organizar prioridades, mas avaliações reais podem considerar exposição, capacidade de detecção, controles existentes, incerteza e outros fatores.

## 3.5 Tratamento de riscos

As respostas mais comuns são:

- **Mitigar:** reduzir a probabilidade ou o impacto;
- **Evitar:** deixar de realizar a atividade que gera o risco;
- **Transferir:** compartilhar parte do impacto por contrato ou seguro;
- **Aceitar:** reconhecer e acompanhar o risco dentro dos limites aprovados.

## 3.6 Gestão de vulnerabilidades

A gestão de vulnerabilidades é um processo contínuo que envolve identificação, classificação, priorização, correção e acompanhamento.

A prioridade não deve depender apenas de uma pontuação. Também deve considerar:

- Importância do ativo;
- Exposição do sistema;
- Existência de correção;
- Possibilidade de exploração;
- Impacto para o negócio;
- Controles compensatórios;
- Requisitos regulatórios.

## 3.7 CVE e CVSS

**CVE (Common Vulnerabilities and Exposures)** é um sistema de identificadores públicos para vulnerabilidades conhecidas.

**CVSS (Common Vulnerability Scoring System)** é um padrão de avaliação de severidade técnica. Sua pontuação auxilia a comparação, mas não substitui a análise contextual de risco de cada organização.

---

# 4. Fundamentos de computadores e sistemas operacionais

## 4.1 Arquitetura básica de computadores

Um computador é composto por elementos que trabalham em conjunto:

- **CPU:** executa instruções;
- **RAM:** armazena temporariamente dados e programas em uso;
- **Armazenamento:** mantém dados de forma persistente;
- **Placa-mãe:** conecta os componentes;
- **Dispositivos de entrada e saída:** permitem interação com o ambiente;
- **Firmware:** fornece funções básicas de inicialização e controle.

## 4.2 Processador e memória

A CPU executa instruções e coordena operações. A memória RAM oferece acesso rápido a dados temporários.

A hierarquia de memória inclui registradores, caches, RAM e armazenamento persistente. Cada nível possui características diferentes de velocidade, capacidade e custo.

## 4.3 Processos e threads

Um processo é uma instância de um programa em execução, com recursos e espaço de memória próprios.

Uma thread é uma unidade de execução dentro de um processo. Processos podem conter várias threads que compartilham determinados recursos.

Problemas de segurança podem surgir de isolamento inadequado, concorrência, permissões excessivas ou gerenciamento incorreto de memória.

## 4.4 Espaço de usuário e espaço de kernel

Sistemas operacionais modernos separam operações comuns das operações privilegiadas.

- **Espaço de usuário:** onde normalmente executam aplicações;
- **Kernel:** núcleo responsável por recursos essenciais, memória, dispositivos e operações privilegiadas.

Essa separação reduz a possibilidade de um programa comum controlar diretamente todo o sistema.

## 4.5 Sistemas de arquivos

Sistemas de arquivos organizam dados em arquivos, diretórios e metadados.

Conceitos relevantes para segurança:

- Proprietário;
- Grupo;
- Permissões;
- Herança;
- ACLs;
- Criptografia;
- Integridade;
- Auditoria;
- Retenção e descarte.

## 4.6 Inicialização e firmware

O processo de inicialização envolve firmware, carregador de inicialização e kernel. A segurança dessa cadeia é importante porque componentes comprometidos em etapas iniciais podem afetar todo o sistema.

Secure Boot é uma tecnologia destinada a verificar componentes autorizados durante a inicialização, conforme a configuração e a cadeia de confiança do equipamento.

---

# 5. Linux e arquitetura de sistemas

## 5.1 O que é Linux?

Linux é o kernel de um sistema operacional. Distribuições combinam o kernel com ferramentas, bibliotecas, gerenciadores de pacotes, ambientes gráficos e aplicações.

Exemplos de distribuições incluem Debian, Ubuntu, Fedora, Arch Linux e outras.

## 5.2 Estrutura geral do sistema

Diretórios comuns em sistemas Linux:

- `/`: raiz do sistema de arquivos;
- `/home`: diretórios pessoais;
- `/etc`: arquivos de configuração;
- `/var`: dados variáveis, como registros;
- `/usr`: programas e recursos do sistema;
- `/tmp`: arquivos temporários;
- `/dev`: interfaces de dispositivos;
- `/proc`: informações do kernel e processos;
- `/sys`: informações e interfaces de dispositivos e kernel;
- `/boot`: componentes relacionados à inicialização.

A organização exata pode variar conforme a distribuição e a configuração.

## 5.3 Usuários, grupos e permissões

Linux utiliza identidades e permissões para controlar o acesso aos recursos.

As permissões tradicionais distinguem:

- Proprietário;
- Grupo;
- Outros usuários.

As permissões básicas incluem leitura, escrita e execução. ACLs podem oferecer controles mais detalhados.

## 5.4 Privilégios administrativos

Contas administrativas possuem capacidade de alterar configurações importantes do sistema.

O uso de privilégios elevados deve ser limitado, rastreável e justificado. Contas comuns devem ser utilizadas para tarefas cotidianas sempre que possível.

## 5.5 Serviços e processos

Serviços são processos que fornecem funções ao sistema ou a outros dispositivos. Exemplos incluem serviços de rede, impressão, sincronização e autenticação.

Serviços desnecessários aumentam a superfície de ataque e devem ser avaliados de acordo com a finalidade do equipamento.

## 5.6 Logs no Linux

Registros do sistema podem conter informações sobre:

- Inicialização;
- Autenticação;
- Falhas;
- Serviços;
- Eventos do kernel;
- Alterações administrativas;
- Aplicações.

Logs são importantes para auditoria, diagnóstico e investigação. Sua proteção exige controle de acesso, retenção adequada e sincronização de horários.

## 5.7 Atualizações e pacotes

Gerenciadores de pacotes facilitam a instalação e manutenção de software. Atualizações corrigem vulnerabilidades, erros e problemas de compatibilidade.

A origem dos pacotes, a assinatura, a integridade e a manutenção do repositório são aspectos importantes para a segurança da cadeia de fornecimento.

---

# 6. Redes de computadores

## 6.1 Conceito de rede

Uma rede conecta dispositivos para permitir comunicação e compartilhamento de recursos.

Redes podem ser classificadas por alcance, arquitetura, meio físico, topologia e finalidade.

## 6.2 Tipos de rede

- **PAN:** rede pessoal de alcance reduzido;
- **LAN:** rede local;
- **WLAN:** rede local sem fio;
- **MAN:** rede metropolitana;
- **WAN:** rede de longa distância.

## 6.3 Topologias

Topologia descreve a organização dos dispositivos e enlaces.

Modelos conhecidos incluem estrela, barramento, anel, malha e árvore. Redes reais podem combinar várias topologias.

## 6.4 Modelo OSI

O modelo OSI organiza a comunicação em sete camadas:

| Camada | Nome | Função geral |
|---|---|---|
| 7 | Aplicação | Serviços utilizados por aplicações |
| 6 | Apresentação | Representação e transformação de dados |
| 5 | Sessão | Organização de sessões de comunicação |
| 4 | Transporte | Comunicação entre processos |
| 3 | Rede | Endereçamento lógico e roteamento |
| 2 | Enlace | Comunicação dentro do enlace local |
| 1 | Física | Transmissão de sinais e bits |

O modelo é uma referência conceitual. Implementações reais nem sempre se encaixam perfeitamente em suas divisões.

## 6.5 Modelo TCP/IP

O modelo TCP/IP é utilizado para compreender a arquitetura da Internet. Uma divisão comum contém:

- Acesso à rede;
- Internet;
- Transporte;
- Aplicação.

## 6.6 Endereços IP

O endereço IP identifica uma interface em uma rede IP.

**IPv4** utiliza endereços de 32 bits.  
**IPv6** utiliza endereços de 128 bits e oferece um espaço de endereçamento muito maior.

Endereços podem ser públicos ou privados, conforme o contexto e a finalidade.

## 6.7 Sub-redes

A divisão em sub-redes organiza endereços IP em segmentos lógicos. Ela ajuda a estruturar redes, controlar tráfego e limitar domínios de comunicação.

## 6.8 MAC e ARP

O endereço MAC identifica uma interface na camada de enlace. O ARP é utilizado em redes IPv4 para relacionar endereços IP a endereços de enlace em uma rede local.

No IPv6, funções relacionadas são atendidas pelo Neighbor Discovery Protocol.

## 6.9 Roteamento e switching

Switches encaminham quadros dentro de redes locais. Roteadores encaminham pacotes entre redes diferentes.

A segmentação adequada reduz comunicação desnecessária e pode limitar a propagação de incidentes.

## 6.10 NAT

Network Address Translation modifica informações de endereçamento em pacotes, frequentemente permitindo que vários dispositivos compartilhem um endereço IPv4 público.

NAT não deve ser confundido com um controle de segurança completo.

---

# 7. Protocolos e serviços de rede

## 7.1 TCP e UDP

**TCP** fornece comunicação orientada à conexão, com mecanismos de ordenação, confirmação e retransmissão.

**UDP** oferece transporte sem conexão e com menos mecanismos incorporados. É utilizado em situações nas quais baixa latência ou simplicidade são importantes.

## 7.2 DNS

O Domain Name System associa nomes de domínio a informações utilizadas na localização de serviços, incluindo endereços IP.

A disponibilidade e a integridade do DNS são importantes para o funcionamento de redes e aplicações.

## 7.3 DHCP

O Dynamic Host Configuration Protocol permite distribuir automaticamente parâmetros de configuração de rede, como endereço IP, gateway e servidores DNS.

## 7.4 HTTP e HTTPS

HTTP é um protocolo de aplicação utilizado na comunicação entre clientes e servidores web.

HTTPS é HTTP protegido por TLS, que oferece confidencialidade, integridade e autenticação do servidor conforme a validação do certificado.

## 7.5 SSH

SSH é um protocolo para comunicação remota segura, utilizado principalmente na administração de sistemas e transferência segura de dados.

A proteção depende de configuração adequada, autenticação forte, controle de acesso e manutenção.

## 7.6 SMTP, IMAP e POP3

São protocolos relacionados ao correio eletrônico:

- SMTP: envio e retransmissão de mensagens;
- IMAP: acesso e sincronização de mensagens no servidor;
- POP3: recuperação de mensagens, normalmente com modelo mais simples.

## 7.7 NTP

Network Time Protocol sincroniza relógios de sistemas. Horários consistentes são essenciais para correlação de logs, auditoria e investigação de incidentes.

---

# 8. Segurança de redes

## 8.1 Superfície de ataque

A superfície de ataque representa os pontos pelos quais um ambiente pode ser exposto a ameaças. Inclui serviços, dispositivos, aplicações, contas, interfaces e conexões.

Reduzir a superfície de ataque significa eliminar exposições desnecessárias e restringir o acesso ao que é essencial.

## 8.2 Firewall

Firewall é um mecanismo que controla tráfego de rede com base em regras e critérios definidos.

Pode atuar em diferentes camadas e assumir formas como:

- Firewall de rede;
- Firewall de host;
- Firewall de próxima geração;
- Firewall de aplicação web.

Um firewall mal configurado pode permitir tráfego indevido ou bloquear serviços legítimos.

## 8.3 IDS e IPS

**IDS (Intrusion Detection System):** identifica possíveis atividades suspeitas e gera alertas.

**IPS (Intrusion Prevention System):** pode atuar automaticamente para bloquear ou limitar tráfego considerado malicioso.

A eficácia depende de regras, contexto, qualidade dos dados e tratamento de falsos positivos e falsos negativos.

## 8.4 Segmentação de rede

Segmentação separa uma rede em zonas com diferentes níveis de confiança e finalidade.

Pode limitar o movimento lateral, proteger ativos críticos e tornar políticas de acesso mais claras.

## 8.5 VPN

Uma VPN cria um canal lógico protegido sobre outra infraestrutura de rede. É utilizada para acesso remoto e comunicação entre localidades.

VPN não elimina a necessidade de autenticação forte, atualização, controle de dispositivos e políticas de acesso.

## 8.6 Wi-Fi e segurança sem fio

Redes sem fio utilizam ondas de rádio e exigem controles específicos.

Aspectos importantes:

- Criptografia moderna;
- Senhas fortes;
- Autenticação adequada;
- Atualização de equipamentos;
- Separação de redes de convidados;
- Desativação de recursos desnecessários;
- Monitoramento de dispositivos conectados.

## 8.7 DDoS

Ataques de negação de serviço distribuída procuram comprometer a disponibilidade de um serviço por meio de grande volume de tráfego ou solicitações.

A defesa pode envolver capacidade distribuída, filtragem, serviços especializados, limitação de requisições e planejamento de continuidade.

---

# 9. Programação aplicada à segurança

## 9.1 Por que programação é importante?

A programação ajuda profissionais de segurança a compreender aplicações, interpretar comportamentos, automatizar tarefas defensivas e identificar problemas de implementação.

Não é obrigatório ser especialista em todas as linguagens, mas entender lógica e estruturas de dados amplia a capacidade de análise.

## 9.2 Fundamentos de programação

Conceitos essenciais:

- Variáveis e constantes;
- Tipos de dados;
- Operadores;
- Condicionais;
- Laços de repetição;
- Funções;
- Estruturas de dados;
- Tratamento de erros;
- Entrada e saída;
- Modularização;
- Testes;
- Depuração.

## 9.3 Estruturas de dados

Estruturas de dados organizam informações. Entre as mais conhecidas estão:

- Arrays e vetores;
- Listas;
- Pilhas;
- Filas;
- Tabelas hash;
- Árvores;
- Grafos;
- Conjuntos;
- Dicionários.

A escolha de uma estrutura afeta desempenho, consumo de memória e complexidade.

## 9.4 Algoritmos e complexidade

Algoritmos definem etapas para resolver problemas. A análise de complexidade estima como o consumo de tempo e memória cresce conforme o tamanho da entrada.

A notação Big O é uma forma comum de expressar limites assintóticos, como O(1), O(log n), O(n), O(n log n) e O(n²).

## 9.5 Segurança no desenvolvimento

Código seguro considera validação de entradas, controle de acesso, tratamento de erros, proteção de segredos, atualização de dependências e revisão de arquitetura.

Também é importante evitar mensagens de erro que revelem informações internas desnecessárias.

---

# 10. Python em cibersegurança

## 10.1 Características da linguagem

Python é uma linguagem de alto nível, interpretada e de propósito geral. É conhecida pela sintaxe legível e pelo ecossistema de bibliotecas.

É utilizada em automação defensiva, análise de dados, integração de sistemas, processamento de logs e desenvolvimento de ferramentas internas.

## 10.2 Conceitos importantes

- Tipos básicos: números, strings e booleanos;
- Estruturas: listas, tuplas, conjuntos e dicionários;
- Controle de fluxo;
- Funções e módulos;
- Classes e objetos;
- Exceções;
- Manipulação de arquivos;
- Serialização de dados;
- Expressões regulares;
- Ambientes virtuais;
- Gerenciamento de dependências.

## 10.3 Bibliotecas e áreas de interesse

O ecossistema Python oferece recursos para:

- Processamento de arquivos;
- Análise de registros;
- Comunicação com APIs;
- Manipulação de JSON e CSV;
- Criptografia por bibliotecas consolidadas;
- Análise estatística;
- Tratamento de dados;
- Testes automatizados.

A escolha de bibliotecas deve considerar manutenção, reputação, documentação, licenças e histórico de segurança.

## 10.4 Cuidados de segurança em Python

Programas precisam tratar entradas como dados não confiáveis, proteger credenciais, evitar exposição de informações sensíveis e controlar dependências.

O uso de bibliotecas criptográficas deve seguir documentação oficial e evitar a criação improvisada de algoritmos próprios.

---

# 11. Linguagem C e segurança de baixo nível

## 11.1 Por que estudar C?

C permite compreender melhor a relação entre software, memória e hardware. É importante em sistemas operacionais, firmware, bibliotecas, componentes de infraestrutura e aplicações de baixo nível.

## 11.2 Conceitos fundamentais

- Tipos e variáveis;
- Operadores;
- Condicionais;
- Laços;
- Funções;
- Arrays;
- Strings;
- Ponteiros;
- Estruturas;
- Alocação dinâmica;
- Arquivos;
- Compilação e ligação;
- Depuração.

## 11.3 Memória

Programas em C trabalham diretamente com conceitos de memória.

Regiões frequentemente discutidas incluem:

- Código do programa;
- Dados globais e estáticos;
- Heap;
- Stack.

A alocação e a liberação corretas de memória são fundamentais para estabilidade e segurança.

## 11.4 Ponteiros

Ponteiros armazenam endereços de memória. Eles são poderosos, mas exigem cuidado com validade, limites, propriedade e tempo de vida dos objetos.

## 11.5 Classes de erros de memória

Entre os problemas conhecidos estão:

- Buffer overflow;
- Acesso após liberação;
- Liberação dupla;
- Vazamento de memória;
- Ponteiro inválido;
- Leitura fora dos limites;
- Escrita fora dos limites;
- Uso de memória não inicializada.

Essas falhas podem causar instabilidade e, em certas condições, comprometer a segurança do sistema.

## 11.6 Desenvolvimento seguro em C

O desenvolvimento seguro envolve gestão cuidadosa de memória, validação de limites, tratamento de erros, interfaces bem definidas e uso de ferramentas de análise e compilação apropriadas.

Também é essencial compreender as proteções oferecidas pelo sistema operacional e pelo compilador, sem depender delas para compensar código incorreto.

---

# 12. Criptografia

## 12.1 Conceito

Criptografia é o estudo e a aplicação de técnicas matemáticas para proteger informações.

Seus objetivos incluem confidencialidade, integridade, autenticação e estabelecimento de confiança.

## 12.2 Criptografia simétrica

Utiliza uma chave compartilhada para cifrar e decifrar dados.

É eficiente para grandes volumes de informação, mas exige proteção e distribuição segura da chave.

## 12.3 Criptografia assimétrica

Utiliza um par de chaves relacionadas:

- Chave pública;
- Chave privada.

A chave pública pode ser compartilhada, enquanto a privada precisa permanecer protegida.

Sistemas assimétricos são utilizados em troca de chaves, assinaturas digitais e mecanismos de autenticação.

## 12.4 Hash criptográfico

Uma função hash transforma uma entrada de tamanho variável em uma saída de tamanho definido.

Propriedades desejáveis incluem resistência à pré-imagem, à segunda pré-imagem e a colisões.

Hash não é sinônimo de criptografia reversível.

## 12.5 Hash de senhas

Senhas devem ser armazenadas com funções próprias para derivação de senhas, como Argon2id, scrypt, bcrypt ou PBKDF2, conforme as recomendações aplicáveis.

O uso de salt individual ajuda a impedir que senhas iguais produzam registros idênticos e dificulta ataques baseados em tabelas pré-computadas.

## 12.6 Assinaturas digitais

Assinaturas digitais permitem verificar a autenticidade e a integridade de mensagens ou documentos, além de oferecer evidências relacionadas à autoria da assinatura, conforme o modelo de confiança.

## 12.7 Certificados digitais e PKI

Uma Public Key Infrastructure (PKI) organiza certificados, autoridades certificadoras, políticas e processos para estabelecer confiança entre identidades e chaves públicas.

## 12.8 TLS

TLS protege comunicações entre aplicações. Ele pode fornecer confidencialidade, integridade e autenticação, conforme a configuração e a validação dos certificados.

## 12.9 Gestão de chaves

A segurança criptográfica depende da proteção durante todo o ciclo de vida das chaves:

- Geração;
- Distribuição;
- Armazenamento;
- Utilização;
- Rotação;
- Revogação;
- Destruição.

Um algoritmo forte não protege um sistema quando as chaves são expostas ou administradas incorretamente.

---

# 13. Identidade, autenticação e autorização

## 13.1 Identificação

Identificação é a declaração de uma identidade, como um nome de usuário ou identificador de conta.

## 13.2 Autenticação

Autenticação é o processo de verificar se a identidade declarada é legítima.

Fatores comuns:

- Algo que a pessoa sabe;
- Algo que a pessoa possui;
- Algo que a pessoa é.

## 13.3 MFA

Autenticação multifator utiliza mais de um fator independente para reduzir o risco de comprometimento de contas.

MFA resistente a phishing, quando disponível, oferece proteção superior a métodos vulneráveis à interceptação ou engenharia social.

## 13.4 Autorização

Autorização determina quais recursos e operações uma identidade autenticada pode acessar.

Autenticação responde “quem é você?”. Autorização responde “o que você pode fazer?”.

## 13.5 Modelos de controle de acesso

- **DAC:** controle discricionário;
- **MAC:** controle obrigatório;
- **RBAC:** controle baseado em funções;
- **ABAC:** controle baseado em atributos.

## 13.6 Gestão do ciclo de vida de identidades

Contas devem ser criadas, alteradas, revisadas e desativadas de maneira controlada.

A saída de funcionários, mudanças de função e contas de terceiros exigem atenção especial para evitar privilégios esquecidos.

## 13.7 Gestão de segredos

Segredos incluem senhas, tokens, chaves privadas, chaves de API e credenciais de serviço.

Eles precisam de armazenamento protegido, acesso mínimo, rotação, monitoramento e procedimentos para revogação.

---

# 14. Segurança de aplicações web

## 14.1 Arquitetura web

Uma aplicação web normalmente envolve:

- Cliente ou navegador;
- Servidor web;
- Aplicação ou API;
- Banco de dados;
- Serviços externos;
- Sistema de autenticação;
- Infraestrutura de hospedagem.

Cada componente pode introduzir riscos próprios e dependências de segurança.

## 14.2 Requisição e resposta HTTP

A comunicação HTTP utiliza métodos, cabeçalhos, caminhos, parâmetros, códigos de status e corpos de mensagem.

A segurança depende de como cada componente interpreta e valida esses dados.

## 14.3 Cookies e sessões

Cookies podem armazenar identificadores de sessão e outras informações. A proteção depende de atributos apropriados, como Secure, HttpOnly e SameSite, além de gestão adequada da sessão.

## 14.4 OWASP Top 10

O OWASP Top 10 apresenta categorias de riscos importantes para aplicações web. A lista é atualizada periodicamente e deve ser consultada em sua versão vigente.

Categorias frequentemente abordadas incluem:

- Controle de acesso quebrado;
- Falhas criptográficas;
- Injeção;
- Projeto inseguro;
- Configuração incorreta de segurança;
- Componentes vulneráveis ou desatualizados;
- Falhas de identificação e autenticação;
- Falhas de integridade de software e dados;
- Falhas de registro e monitoramento;
- Tratamento incorreto de condições excepcionais.

A classificação e os nomes exatos podem mudar entre versões.

## 14.5 Injeção

Ocorre quando dados não confiáveis são interpretados como parte de uma instrução ou consulta.

A prevenção envolve separação entre dados e comandos, consultas parametrizadas, validação contextual e uso correto de APIs.

## 14.6 Cross-Site Scripting (XSS)

XSS é uma classe de falha na qual conteúdo controlado por terceiros é interpretado pelo navegador como código ativo.

A prevenção envolve codificação de saída contextual, sanitização apropriada, políticas de segurança de conteúdo e desenho seguro de aplicações.

## 14.7 Cross-Site Request Forgery (CSRF)

CSRF envolve induzir um navegador autenticado a enviar uma solicitação não desejada a um serviço.

Controles incluem tokens anti-CSRF, atributos adequados de cookies, verificação de origem e desenho cuidadoso de operações sensíveis.

## 14.8 Controle de acesso quebrado

Acontece quando uma aplicação não aplica corretamente as permissões necessárias para acessar recursos ou executar operações.

A autorização deve ser verificada no servidor em cada operação relevante, não apenas na interface visual.

## 14.9 APIs

APIs permitem que sistemas diferentes troquem dados e solicitem operações.

Sua segurança envolve autenticação, autorização, limitação de requisições, validação, proteção de dados, versionamento e monitoramento.

## 14.10 Segurança de bancos de dados

Bancos de dados armazenam informações críticas. A proteção inclui:

- Privilégios mínimos;
- Autenticação;
- Criptografia em trânsito e em repouso;
- Consultas parametrizadas;
- Backup;
- Auditoria;
- Atualizações;
- Separação de ambientes;
- Proteção de credenciais.

---

# 15. Vulnerabilidades e gestão de correções

## 15.1 Tipos de vulnerabilidade

Vulnerabilidades podem ser classificadas por origem:

- Falhas de implementação;
- Falhas de configuração;
- Falhas de arquitetura;
- Falhas de autenticação;
- Falhas de autorização;
- Falhas criptográficas;
- Falhas de validação;
- Falhas de gerenciamento de memória;
- Dependências desatualizadas.

## 15.2 Vulnerabilidades conhecidas e desconhecidas

Uma vulnerabilidade conhecida possui informações públicas ou internas disponíveis.

Uma vulnerabilidade desconhecida pela organização pode existir mesmo sem um identificador público. A ausência de um CVE não significa ausência de risco.

## 15.3 Zero-day

O termo zero-day é utilizado para vulnerabilidades para as quais ainda não existe uma correção amplamente disponível no momento relevante, ou que estão sendo exploradas antes que a defesa consiga responder adequadamente.

## 15.4 Gestão de patches

Patch management é o processo de acompanhar, avaliar, testar, distribuir e verificar atualizações.

O processo precisa equilibrar urgência, compatibilidade, disponibilidade e criticidade dos ativos.

## 15.5 Configuração segura

Hardening é o fortalecimento de sistemas por meio da redução de componentes, serviços, permissões e configurações desnecessárias.

A configuração segura deve ser documentada e revisada.

---

# 16. Malware e ameaças digitais

## 16.1 O que é malware?

Malware é um software ou código desenvolvido para realizar atividades maliciosas ou não autorizadas.

## 16.2 Tipos comuns

- **Vírus:** código que pode se anexar a outros arquivos ou programas;
- **Worm:** pode se propagar entre sistemas;
- **Trojan:** apresenta-se como algo legítimo, mas possui função maliciosa;
- **Ransomware:** busca bloquear ou criptografar dados e exigir pagamento;
- **Spyware:** coleta informações sem autorização;
- **Rootkit:** procura ocultar atividades ou manter privilégios;
- **Bot:** dispositivo comprometido controlado remotamente;
- **Keylogger:** registra entradas de teclado;
- **Adware malicioso:** apresenta publicidade abusiva ou participa de atividades indesejadas.

## 16.3 Vetores de infecção

Entre os caminhos de comprometimento estão anexos maliciosos, downloads não confiáveis, falhas de software, credenciais roubadas, dispositivos removíveis e cadeias de fornecimento comprometidas.

## 16.4 Indicadores de comprometimento

Indicadores de comprometimento (IoCs) são elementos que podem sugerir atividade maliciosa, como:

- Hashes de arquivos;
- Domínios;
- Endereços IP;
- Nomes de arquivos;
- Chaves de registro;
- Eventos de autenticação;
- Padrões de comunicação;
- Alterações inesperadas no sistema.

Um indicador isolado não prova necessariamente que houve comprometimento. É necessário avaliar contexto e confiabilidade.

## 16.5 Defesa contra malware

A proteção combina atualizações, controle de aplicações, privilégios mínimos, filtros, proteção de endpoint, backup, segmentação, conscientização e resposta a incidentes.

---

# 17. Engenharia social e segurança humana

## 17.1 Conceito

Engenharia social é o uso de manipulação psicológica ou contextual para induzir pessoas a revelar informações, realizar ações ou conceder acesso.

Ela explora confiança, urgência, medo, curiosidade, autoridade e hábitos cotidianos.

## 17.2 Phishing

Phishing utiliza mensagens ou páginas fraudulentas para tentar obter credenciais, informações financeiras ou outras ações.

Variações incluem:

- Spear phishing: direcionado a uma pessoa ou grupo;
- Whaling: direcionado a pessoas em posições de alta responsabilidade;
- Smishing: realizado por mensagens SMS;
- Vishing: realizado por chamadas de voz;
- Business Email Compromise: fraude envolvendo comunicação empresarial.

## 17.3 Sinais de alerta

- Urgência incomum;
- Solicitação inesperada de credenciais;
- Remetente ou domínio suspeito;
- Anexos inesperados;
- Alterações de dados bancários;
- Pedidos para ignorar procedimentos;
- Links incompatíveis com a organização apresentada.

## 17.4 Cultura de segurança

Uma cultura de segurança incentiva comunicação de incidentes, dúvidas e erros sem medo de punição automática.

Treinamento deve ser contínuo, compreensível e adequado às funções das pessoas.

---

# 18. Monitoramento e detecção

## 18.1 Por que monitorar?

Monitoramento permite acompanhar a saúde dos sistemas, identificar comportamentos anormais e fornecer informações para decisões de segurança.

## 18.2 Logs

Logs registram eventos de sistemas, aplicações, redes e serviços.

Um registro útil pode conter:

- Data e hora;
- Origem;
- Identidade relacionada;
- Tipo de evento;
- Recurso envolvido;
- Resultado;
- Contexto técnico.

## 18.3 SIEM

SIEM (Security Information and Event Management) reúne e correlaciona eventos de várias fontes para apoiar monitoramento, investigação e geração de alertas.

## 18.4 SOC

SOC (Security Operations Center) é uma função ou estrutura responsável por monitorar e coordenar atividades de segurança.

Pode incluir analistas, processos, ferramentas, gestão de alertas e comunicação com outras equipes.

## 18.5 EDR e XDR

**EDR** monitora endpoints e ajuda a identificar, investigar e responder a ameaças nesses dispositivos.

**XDR** busca correlacionar informações de múltiplas camadas, como endpoints, rede, identidade, e-mail e nuvem, conforme a solução.

## 18.6 Falsos positivos e falsos negativos

- **Falso positivo:** atividade legítima classificada como suspeita;
- **Falso negativo:** atividade maliciosa que não foi identificada.

O equilíbrio entre detecção e ruído é importante para a eficiência operacional.

## 18.7 Inteligência de ameaças

Threat intelligence é a análise de informações sobre ameaças, agentes, técnicas, infraestrutura e tendências.

Seu valor depende de relevância, atualidade, confiabilidade e aplicação ao contexto da organização.

---

# 19. Resposta a incidentes

## 19.1 O que é um incidente?

Incidente de segurança é um evento ou conjunto de eventos que compromete ou ameaça a confidencialidade, integridade, disponibilidade ou o cumprimento de políticas de segurança.

Nem todo alerta é um incidente confirmado.

## 19.2 Etapas de resposta

Um ciclo comum inclui:

1. Preparação;
2. Identificação e análise;
3. Contenção;
4. Erradicação;
5. Recuperação;
6. Lições aprendidas.

As etapas podem se sobrepor conforme a situação.

## 19.3 Preparação

Envolve políticas, responsabilidades, contatos, ferramentas, treinamento, planos e critérios de escalonamento.

## 19.4 Identificação

Busca determinar o que aconteceu, quais ativos foram afetados, quando começou, qual é a extensão e quais evidências estão disponíveis.

## 19.5 Contenção

Procura limitar o impacto e impedir a expansão do incidente. As decisões precisam considerar continuidade, preservação de evidências e segurança das pessoas e serviços.

## 19.6 Erradicação

Consiste em remover a causa e os elementos maliciosos identificados, corrigindo também as condições que permitiram o incidente.

## 19.7 Recuperação

Envolve restaurar sistemas de forma controlada, validar sua integridade e acompanhar sinais de recorrência.

## 19.8 Lições aprendidas

Após o incidente, a organização deve registrar causas, decisões, impactos, falhas de processo e melhorias necessárias.

---

# 20. Forense digital

## 20.1 Conceito

Forense digital é a área responsável por identificar, preservar, examinar e apresentar evidências digitais de maneira tecnicamente confiável.

## 20.2 Fontes de evidência

- Arquivos;
- Sistemas de arquivos;
- Memória;
- Logs;
- Dispositivos móveis;
- Tráfego de rede;
- Serviços em nuvem;
- Registros de aplicações;
- Metadados.

## 20.3 Integridade de evidências

A integridade busca garantir que a evidência não tenha sido alterada de maneira não documentada.

Funções hash podem auxiliar na verificação de integridade, mas não substituem procedimentos completos de preservação.

## 20.4 Cadeia de custódia

A cadeia de custódia documenta a história da evidência, incluindo coleta, identificação, armazenamento, transferência, acesso e análise.

## 20.5 Linha do tempo

A análise temporal organiza eventos em sequência. Diferenças de fuso horário, relógios incorretos e atraso de registros podem afetar conclusões.

## 20.6 Relatório forense

Um relatório deve separar fatos observados, métodos utilizados, limitações, interpretações e conclusões. Deve ser claro, reproduzível e tecnicamente fundamentado.

---

# 21. Segurança em nuvem

## 21.1 Conceito de computação em nuvem

Computação em nuvem oferece recursos computacionais sob demanda, como processamento, armazenamento, bancos de dados, redes e aplicações.

## 21.2 Modelos de serviço

- **IaaS:** infraestrutura como serviço;
- **PaaS:** plataforma como serviço;
- **SaaS:** software como serviço.

Cada modelo distribui responsabilidades de forma diferente entre provedor e cliente.

## 21.3 Modelos de implantação

- Nuvem pública;
- Nuvem privada;
- Nuvem híbrida;
- Ambientes multicloud.

## 21.4 Modelo de responsabilidade compartilhada

O provedor protege componentes sob sua responsabilidade, enquanto o cliente continua responsável por aspectos como identidades, dados, configurações e aplicações, conforme o serviço contratado.

A divisão exata varia entre provedores e modelos de serviço.

## 21.5 Riscos comuns

- Armazenamento exposto;
- Permissões excessivas;
- Credenciais vazadas;
- Configuração inadequada;
- APIs desprotegidas;
- Falta de monitoramento;
- Dependência de terceiros;
- Ausência de estratégia de recuperação.

## 21.6 Identidade em nuvem

IAM (Identity and Access Management) administra identidades, funções e permissões. O desenho deve seguir menor privilégio, segregação de funções e revisão periódica.

## 21.7 Proteção de dados em nuvem

A proteção envolve classificação, criptografia, gestão de chaves, localização, retenção, exclusão, backup e controle de acesso.

---

# 22. Containers, virtualização e DevSecOps

## 22.1 Virtualização

Virtualização permite executar ambientes computacionais isolados sobre uma infraestrutura física compartilhada.

Máquinas virtuais possuem sistemas operacionais convidados e recursos virtuais administrados por um hypervisor.

## 22.2 Containers

Containers empacotam aplicações e dependências utilizando recursos de isolamento do sistema operacional.

Eles geralmente compartilham o kernel do host, diferentemente de máquinas virtuais tradicionais.

## 22.3 Segurança de containers

Aspectos importantes incluem:

- Imagens confiáveis;
- Dependências atualizadas;
- Privilégios mínimos;
- Isolamento;
- Gestão de segredos;
- Controle de rede;
- Monitoramento;
- Proteção do host;
- Assinatura e procedência de artefatos.

## 22.4 Kubernetes

Kubernetes é uma plataforma de orquestração de containers.

Sua segurança envolve identidade, autorização, isolamento de workloads, proteção de secrets, políticas de rede, configuração de componentes e atualização do ambiente.

## 22.5 DevSecOps

DevSecOps integra segurança ao ciclo de desenvolvimento e operação de software.

O objetivo é tratar segurança como responsabilidade compartilhada e contínua, e não como uma etapa isolada no fim do projeto.

## 22.6 CI/CD

Integração contínua e entrega ou implantação contínua automatizam etapas de construção, teste e publicação de software.

A segurança de pipelines exige proteção de credenciais, revisão de permissões, controle de dependências e integridade dos artefatos.

## 22.7 Supply chain security

A cadeia de fornecimento de software inclui código, bibliotecas, ferramentas, serviços, pipelines e artefatos.

A confiança depende de procedência, integridade, atualização, transparência e controle de dependências.

---

# 23. Governança, riscos e conformidade

## 23.1 Governança de segurança

Governança define direção, responsabilidades, políticas e mecanismos de supervisão para que a segurança esteja alinhada aos objetivos da organização.

## 23.2 Políticas, normas e procedimentos

- **Política:** estabelece princípios e regras gerais;
- **Norma:** define requisitos específicos;
- **Procedimento:** descreve como uma atividade deve ser realizada;
- **Diretriz:** orienta decisões e comportamentos.

## 23.3 Gestão de riscos corporativos

A gestão de riscos integra segurança às decisões da organização. Ela considera impacto financeiro, operacional, legal, reputacional e estratégico.

## 23.4 ISO/IEC 27001

A ISO/IEC 27001 estabelece requisitos para um Sistema de Gestão de Segurança da Informação (SGSI).

Seu foco inclui contexto organizacional, liderança, planejamento, suporte, operação, avaliação de desempenho e melhoria.

## 23.5 ISO/IEC 27002

A ISO/IEC 27002 fornece orientações e controles de referência para segurança da informação.

## 23.6 NIST Cybersecurity Framework

O NIST Cybersecurity Framework organiza resultados de segurança em funções amplas:

- Govern;
- Identify;
- Protect;
- Detect;
- Respond;
- Recover.

O framework auxilia organizações a compreender, priorizar e comunicar atividades de gestão de risco cibernético.

## 23.7 Auditoria

Auditoria avalia se controles, processos e evidências atendem a critérios definidos.

Uma auditoria deve ter escopo, critérios, independência apropriada, documentação e comunicação de resultados.

## 23.8 Conformidade

Conformidade é o atendimento a leis, regulamentos, contratos, políticas e padrões aplicáveis.

Estar em conformidade não garante ausência de incidentes, mas contribui para uma gestão mais estruturada.

---

# 24. Privacidade e LGPD

## 24.1 Dados pessoais

Dado pessoal é informação relacionada a pessoa natural identificada ou identificável.

Dados pessoais sensíveis possuem proteção especial na LGPD e incluem categorias definidas pela legislação.

## 24.2 Princípios da LGPD

A LGPD estabelece princípios como:

- Finalidade;
- Adequação;
- Necessidade;
- Livre acesso;
- Qualidade dos dados;
- Transparência;
- Segurança;
- Prevenção;
- Não discriminação;
- Responsabilização e prestação de contas.

## 24.3 Agentes de tratamento

A legislação define papéis como controlador e operador. O controlador toma decisões referentes ao tratamento; o operador realiza o tratamento em nome do controlador, conforme instruções e responsabilidades aplicáveis.

## 24.4 Bases legais

O tratamento de dados pessoais precisa estar fundamentado em uma hipótese legal prevista na LGPD. Consentimento é uma dessas hipóteses, mas não é a única.

## 24.5 Direitos dos titulares

A LGPD prevê direitos relacionados à confirmação de tratamento, acesso, correção, informação, anonimização, bloqueio, eliminação e outras situações previstas em lei.

## 24.6 Segurança e incidentes

Organizações devem adotar medidas técnicas e administrativas para proteger dados pessoais. Incidentes que possam acarretar risco ou dano relevante podem exigir comunicação conforme as regras e orientações da ANPD.

## 24.7 Privacidade desde a concepção

Privacy by Design considera privacidade desde o planejamento de produtos, serviços e processos, em vez de tratá-la apenas depois da implementação.

---

# 25. Arquitetura de segurança

## 25.1 Conceito

Arquitetura de segurança é a organização dos controles, componentes, políticas e relações que protegem um ambiente tecnológico.

Ela deve acompanhar os requisitos de negócio e considerar ameaças, dependências e limitações.

## 25.2 Segmentação e zonas de confiança

Ambientes podem ser divididos em zonas com diferentes níveis de confiança, como redes de usuários, servidores, administração, convidados e sistemas críticos.

A comunicação entre zonas deve ser controlada e justificada.

## 25.3 Segurança de endpoints

Endpoints incluem computadores, notebooks, servidores, celulares e outros dispositivos conectados.

Sua proteção envolve atualização, criptografia, controle de aplicações, proteção contra malware, gestão de identidade e monitoramento.

## 25.4 Segurança física

A segurança digital depende também da proteção física de equipamentos, instalações e mídias.

Controles podem incluir acesso restrito, vigilância, proteção ambiental, inventário e descarte seguro.

## 25.5 Gestão de configuração

A gestão de configuração mantém registro e controle sobre componentes, versões, parâmetros e alterações do ambiente.

Mudanças precisam ser avaliadas, aprovadas, documentadas e acompanhadas.

---

# 26. Continuidade de negócios e recuperação

## 26.1 Continuidade de negócios

Continuidade de negócios é a capacidade de manter atividades essenciais durante e após uma interrupção.

## 26.2 Análise de impacto no negócio

BIA (Business Impact Analysis) identifica processos críticos, dependências e consequências de interrupções.

## 26.3 RTO e RPO

- **RTO:** tempo-alvo para restaurar um serviço após interrupção;
- **RPO:** perda máxima de dados medida em tempo que a organização considera aceitável.

Esses objetivos devem ser definidos de acordo com necessidades reais do negócio.

## 26.4 Backup

Backup é uma cópia de dados destinada à recuperação.

Uma estratégia adequada considera frequência, retenção, criptografia, separação, proteção contra alteração e testes periódicos de restauração.

## 26.5 Recuperação de desastres

Disaster Recovery envolve processos e recursos para restaurar sistemas e serviços após eventos graves.

O plano deve identificar responsabilidades, dependências, prioridades, recursos alternativos e critérios para retorno à operação normal.

---

# 27. Ética, legislação e responsabilidade profissional

## 27.1 Autorização

Atividades de segurança devem respeitar propriedade, privacidade, escopo e autorização.

O fato de uma ferramenta estar disponível não concede permissão para utilizá-la contra sistemas de terceiros.

## 27.2 Escopo

Escopo define quais sistemas, dados, períodos e atividades estão autorizados em uma avaliação.

Atividades fora do escopo podem causar danos, violar contratos ou configurar ilícitos.

## 27.3 Responsabilidade

Profissionais devem proteger informações obtidas durante o trabalho, comunicar riscos de maneira responsável e evitar divulgar dados sensíveis.

## 27.4 Divulgação responsável

Quando uma falha é identificada, a comunicação deve buscar reduzir danos, respeitar os canais definidos e permitir que responsáveis avaliem e corrijam o problema.

## 27.5 Legislação brasileira

A atuação profissional deve observar normas aplicáveis, incluindo a LGPD, o Marco Civil da Internet e disposições do Código Penal relacionadas a delitos informáticos, além de contratos e regras setoriais.

A interpretação jurídica depende dos fatos e deve ser feita por profissionais habilitados quando necessário.

---

# 28. Carreiras em cibersegurança

## 28.1 Analista SOC

Monitora alertas, analisa eventos, identifica possíveis incidentes e realiza escalonamentos.

Conhecimentos relevantes: redes, sistemas operacionais, logs, SIEM, EDR e resposta a incidentes.

## 28.2 Analista de segurança da informação

Atua em políticas, controles, riscos, conscientização, auditoria e proteção de ativos.

## 28.3 Engenheiro de segurança

Projeta, implementa e mantém controles técnicos em redes, sistemas, aplicações e nuvem.

## 28.4 Pentester autorizado

Realiza avaliações de segurança dentro de um escopo formalmente autorizado, documentando riscos e recomendações. O trabalho exige metodologia, cuidado com impacto e respeito aos limites definidos.

## 28.5 Analista de vulnerabilidades

Organiza informações sobre falhas, avalia criticidade, acompanha correções e comunica riscos técnicos.

## 28.6 Analista de resposta a incidentes

Investiga eventos, coordena contenção, apoia recuperação e registra lições aprendidas.

## 28.7 Especialista em forense digital

Trabalha com preservação, análise e apresentação de evidências digitais.

## 28.8 Engenheiro DevSecOps

Integra controles de segurança a processos de desenvolvimento, automação, infraestrutura e entrega de software.

## 28.9 Arquiteto de segurança

Define modelos e padrões de proteção para sistemas e organizações, considerando requisitos técnicos, operacionais e de negócio.

## 28.10 Competências profissionais

Além do conhecimento técnico, são importantes:

- Comunicação clara;
- Escrita técnica;
- Pensamento crítico;
- Organização;
- Trabalho em equipe;
- Ética;
- Capacidade de investigação;
- Aprendizagem contínua;
- Compreensão de riscos;
- Inglês técnico.

---

# 29. Glossário

| Termo | Significado |
|---|---|
| ACL | Lista de controle de acesso |
| API | Interface de programação de aplicações |
| Ativo | Recurso que possui valor e precisa de proteção |
| Autenticação | Verificação de identidade |
| Autorização | Definição de permissões |
| Backup | Cópia destinada à recuperação |
| CVE | Identificador público de vulnerabilidade |
| CVSS | Sistema de pontuação de severidade de vulnerabilidades |
| DDoS | Negação de serviço distribuída |
| DNS | Sistema de nomes de domínio |
| EDR | Detecção e resposta em endpoints |
| Firewall | Controle de tráfego de rede |
| Hash | Resumo produzido por função matemática |
| IDS | Sistema de detecção de intrusão |
| IoC | Indicador de comprometimento |
| IPS | Sistema de prevenção de intrusão |
| LGPD | Lei Geral de Proteção de Dados Pessoais |
| MFA | Autenticação multifator |
| Malware | Software ou código malicioso |
| NIST | Instituto Nacional de Padrões e Tecnologia dos EUA |
| Patch | Atualização ou correção de software |
| PKI | Infraestrutura de chaves públicas |
| Ransomware | Malware associado à extorsão e bloqueio de dados |
| RBAC | Controle de acesso baseado em funções |
| SIEM | Gestão de eventos e informações de segurança |
| SOC | Centro ou função de operações de segurança |
| TLS | Protocolo de segurança da camada de transporte |
| VPN | Rede privada virtual |
| XDR | Detecção e resposta estendidas |

---

# 30. Trilha de evolução do conhecimento

A sequência abaixo organiza os conhecimentos em uma ordem de dependência conceitual. Ela não representa uma exigência rígida: diferentes formações e funções podem exigir aprofundamentos distintos.

## Etapa 1 — Fundamentos

Conhecimentos centrais:

- Informática;
- Arquitetura de computadores;
- Sistemas operacionais;
- Redes;
- Protocolos;
- Lógica de programação.

**Resultado esperado:** compreender como computadores, sistemas e redes funcionam.

## Etapa 2 — Administração e programação

Conhecimentos centrais:

- Linux;
- Permissões;
- Processos;
- Serviços;
- Logs;
- Python;
- C;
- Git;
- Estruturas de dados.

**Resultado esperado:** compreender o funcionamento interno dos sistemas e os fundamentos de software.

## Etapa 3 — Fundamentos de segurança

Conhecimentos centrais:

- Tríade CIA;
- Identidade e acesso;
- Gestão de riscos;
- Ameaças e vulnerabilidades;
- Criptografia;
- Segurança de redes;
- Segurança de aplicações.

**Resultado esperado:** entender como riscos surgem e quais princípios orientam sua redução.

## Etapa 4 — Operações de segurança

Conhecimentos centrais:

- Monitoramento;
- SIEM;
- EDR;
- Inteligência de ameaças;
- Gestão de vulnerabilidades;
- Resposta a incidentes;
- Forense digital.

**Resultado esperado:** compreender como organizações identificam, investigam e respondem a eventos de segurança.

## Etapa 5 — Ambientes modernos

Conhecimentos centrais:

- Nuvem;
- Containers;
- Kubernetes;
- DevSecOps;
- Segurança de APIs;
- Cadeia de fornecimento de software;
- Arquitetura Zero Trust.

**Resultado esperado:** compreender os desafios de segurança em infraestruturas e processos modernos.

## Etapa 6 — Governança e especialização

Conhecimentos centrais:

- ISO/IEC 27001;
- NIST Cybersecurity Framework;
- LGPD;
- Auditoria;
- Continuidade de negócios;
- Arquitetura de segurança;
- Ética e legislação.

**Resultado esperado:** relacionar controles técnicos, responsabilidades organizacionais e requisitos legais.

---

# Referências para estudo teórico

As fontes abaixo são pontos de partida reconhecidos. Consulte sempre as versões atuais dos documentos e padrões.

- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)
- [NIST Computer Security Resource Center](https://csrc.nist.gov/)
- [OWASP](https://owasp.org/)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [CISA — Cybersecurity](https://www.cisa.gov/cybersecurity)
- [ANPD — Autoridade Nacional de Proteção de Dados](https://www.gov.br/anpd/pt-br)
- [CERT.br](https://cert.br/)
- [Documentação oficial do Linux](https://www.kernel.org/doc/)
- [Python Documentation](https://docs.python.org/3/)
- [Documentação da linguagem C — cppreference](https://en.cppreference.com/w/c)
- [IETF RFC Editor](https://www.rfc-editor.org/)

---

# Conclusão

Cibersegurança exige uma combinação de fundamentos técnicos, capacidade analítica, visão de risco e responsabilidade profissional. O conhecimento sólido começa pela compreensão de computadores, sistemas operacionais, redes e programação. Em seguida, amplia-se para proteção de aplicações, criptografia, monitoramento, resposta a incidentes, nuvem e governança.

Este manual é uma base teórica de consulta. Ele não substitui documentação oficial, normas completas, formação especializada ou orientação jurídica. Seu conteúdo deve ser atualizado à medida que tecnologias, padrões e ameaças evoluem.

**Princípio central: proteger sistemas e informações, respeitar pessoas e atuar sempre com autorização e responsabilidade.**
