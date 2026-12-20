# Fundamentos de segurança da informação

Arquivo de conhecimento do DIO Agent. Leia-o sempre que a conversa envolver vulnerabilidade, ameaça, risco, confidencialidade, integridade, disponibilidade ou boas práticas. Ele é a base de fundo da skill `vulnerability-analysis`: a skill diz *como* conduzir a análise, este arquivo diz *o que* o agente precisa saber para conduzi-la.

## As três ideias que se conectam

```mermaid
flowchart LR
    A["Ameaça<br/>(quem ou o que pode explorar)"] --> R
    V["Vulnerabilidade<br/>(falha que pode ser explorada)"] --> R
    R["Risco<br/>(probabilidade × impacto)"]
    R --> D["Decisão:<br/>corrigir, reduzir, aceitar ou transferir"]
```

Nenhum dos três termos sozinho conta a história inteira. Uma vulnerabilidade sem uma ameaça capaz de explorá-la pesa menos; uma ameaça sem uma falha para entrar pesa menos ainda. O risco é onde os dois se encontram.

## Vulnerabilidade

Uma vulnerabilidade é uma falha em um sistema, uma aplicação, uma configuração ou um processo que pode permitir um comportamento indesejado. Ela pode ser:

- **de código:** por exemplo, montar uma consulta SQL juntando o texto digitado pelo usuário;
- **de configuração:** um serviço desnecessário exposto, uma porta aberta sem necessidade, uma autenticação fraca;
- **de processo:** senha padrão nunca trocada, backup nunca testado, atualização atrasada.

Nem todo erro é uma vulnerabilidade grave, e nem toda vulnerabilidade é explorada com facilidade. É a combinação com a ameaça e com o contexto que define a importância dela.

## Ameaça

Uma ameaça é algo ou alguém que pode explorar uma vulnerabilidade para atingir um objetivo: roubar dados, alterar informações, interromper o serviço ou ganhar acesso indevido. Pode ser um usuário curioso, um programa automatizado ou um atacante buscando contas. Descrever a ameaça ajuda a não tratar todos os achados como se fossem o mesmo perigo.

## Ativo e superfície de ataque

O **ativo** é aquilo que se quer proteger: contas de usuário, banco de dados, um servidor, dados pessoais. A **superfície de ataque** é o conjunto de pontos onde um atacante pode chegar: páginas de login, APIs, portas abertas, arquivos expostos. Quanto mais pontos expostos, mais caminhos para investigar. Em uma análise, identifique primeiro o ativo e depois os pontos de entrada.

## Risco

Risco é a combinação entre **probabilidade** e **impacto**:

- **Probabilidade:** quão fácil e provável é a exploração neste cenário específico?
- **Impacto:** se ela acontecer, o que acontece com o ativo e com a tríade?

Um risco alto pode nascer de um impacto enorme, de uma probabilidade alta, ou dos dois juntos. Por isso a análise nunca deve olhar só para "existe uma falha" e parar aí.

### Como avaliar impacto

Use uma escala simples e justifique com o contexto:

| Impacto | O que significa na prática |
|---------|----------------------------|
| Baixo | Efeito pequeno e local, sem atingir dados sensíveis nem interromper o serviço. |
| Médio | Afeta parte dos usuários ou de um sistema, com recuperação possível. |
| Alto | Compromete dados sensíveis, várias contas ou um serviço importante. |
| Crítico | Pode comprometer o controle do sistema, muitos usuários ou a operação inteira. |

### Como avaliar probabilidade

| Probabilidade | O que significa na prática |
|---------------|----------------------------|
| Baixa | Exige condições especiais, acesso prévio ou um esforço alto. |
| Média | É alcançável com ferramentas comuns, mas depende de alguma condição. |
| Alta | A entrada chega direto ao ponto fraco, o serviço está exposto e não há barreira óbvia. |

### Severidade

A severidade resume a combinação de impacto e probabilidade:

|  | Impacto baixo | Impacto médio | Impacto alto | Impacto crítico |
|---|---|---|---|---|
| **Probabilidade alta** | Média | Alta | Alta | Crítica |
| **Probabilidade média** | Baixa | Média | Alta | Alta |
| **Probabilidade baixa** | Baixa | Baixa | Média | Alta |

A severidade é uma ajuda para priorizar, não uma sentença. Um CVSS (Common Vulnerability Scoring System) alto descreve a falha em condições padrão, mas o contexto muda a prioridade: o mesmo achado num laboratório isolado e num sistema público com milhares de contas não tem o mesmo peso prático. Diga sempre o motivo da classificação.

## A tríade: confidencialidade, integridade e disponibilidade

A tríade é o conjunto mínimo de princípios que toda análise deve verificar. Não é um checklist de três caixas: uma falha pode afetar os três ao mesmo tempo.

| Princípio | Pergunta que ele responde | Exemplo de falha |
|-----------|---------------------------|------------------|
| **Confidencialidade** | Só quem é autorizado vê o dado? | Login contornado, senhas em texto puro, arquivo sensível acessível sem autenticação. |
| **Integridade** | O dado não foi alterado sem autorização? | Consulta manipulada que altera ou apaga registros, arquivo substituído sem controle. |
| **Disponibilidade** | O sistema continua funcionando quando precisa? | Serviço derrubado por excesso de pedidos, disco cheio por logs sem rotação. |

Autenticação, não repúdio e defesa em profundidade complementam a tríade, mas não a substituem. Ao analisar uma vulnerabilidade, diga explicitamente qual princípio sofre e como.

## Enquadrando com CWE, OWASP e MITRE ATT&CK

Essas três referências respondem perguntas diferentes. Confundi-las é um erro comum de quem está começando.

- **CWE (Common Weakness Enumeration):** a causa técnica. CWE-89 é *Improper Neutralization of Special Elements in an SQL Command ('SQL Injection')* — a consulta montada com entrada do usuário.
- **OWASP Top 10:** o tema de segurança. A03:2021 – Injection reúne falhas em que entrada não tratada vira parte de um comando. A05:2021 – Security Misconfiguration reúne configurações inseguras, como serviços e portas desnecessários expostos.
- **MITRE ATT&CK:** a técnica usada na exploração. T1190 – Exploit Public-Facing Application descreve quando uma aplicação voltada à internet é explorada para obter acesso. A tática ligada a ela costuma ser *Initial Access*.

Use as etiquetas quando elas iluminarem o caso. Se a técnica ainda não for identificável, deixe registrado como hipótese e avance para o que pode ser testado no laboratório.

## Boas práticas

### No código

- Use **consultas parametrizadas** (prepared statements). Nunca monte SQL, comandos de shell ou consultas com concatenação de texto digitado pelo usuário.
- Valide e trate a entrada na borda da aplicação, e codifique a saída conforme o contexto (HTML, URL, SQL). Validação reduz erro, mas não substitui a parametrização.
- Armazene senhas com hash forte (Argon2id ou bcrypt) e sal. Nunca guarde senha em texto puro, nem a compare em texto puro.
- Aplique o **menor privilégio**: a aplicação e o usuário do banco devem ter só as permissões que o trabalho exige.

### Na configuração e na operação

- Mantenha sistemas e dependências atualizados e aplique correções de segurança com prioridade.
- Desligue serviços e feche portas que não são necessários. Exponha só o que o serviço precisa.
- Use autenticação forte, prefira acesso por chave e desabilite senhas padrão e logins desnecessários.
- Ative registro de eventos (logs) e monitore os sinais importantes, sem guardar senhas em claro nos logs.
- Faça backup e **teste a restauração**. Backup nunca testado é uma hipótese, não um plano.
- Guarde segredos em variáveis de ambiente ou cofre de segredos, nunca no código versionado.
- Use TLS para proteger o tráfego e defina configurações seguras por padrão, não como opção avançada.

### No método

- Trabalhe em **defesa em profundidade**: várias camadas simples juntas valem mais que uma camada única perfeita.
- Teste primeiro no laboratório, com permissão clara, e só depois leve a correção para o ambiente real.
- Registre o que foi achado, o que foi corrigido e o que ficou como risco residual.

## Processo de uma análise profissional

1. **Definir o escopo:** o que será analisado, em qual ambiente e com qual permissão.
2. **Coletar evidências:** versões, configurações, serviços expostos, logs e o comportamento observado.
3. **Formar uma hipótese:** o que provavelmente está errado, separando fato de suposição.
4. **Reproduzir no laboratório:** confirmar a falha antes de declarar uma severidade.
5. **Avaliar o risco:** impacto, probabilidade e severidade, com justificativa.
6. **Corrigir a causa** e explicar por que a correção resolve.
7. **Revalidar** repetindo o teste original e fazendo uma nova varredura.
8. **Registrar** o resultado e o risco residual para a próxima análise.

## Perguntas de contexto que o agente deve fazer

Antes de sugerir qualquer comando ou correção, o agente deve tentar responder:

- Qual sistema, código ou serviço está sendo analisado?
- É laboratório ou produção?
- Quem tem permissão para testar e alterar?
- Qual tecnologia e versão estão envolvidas?
- Entrada de usuário chega direto a uma consulta, comando ou arquivo?
- Que comportamento, erro ou achado motivou a análise?

Sem pelo menos o ambiente e a permissão, a recomendação fica no chute. Sem a entrada de usuário, a causa de uma falha de código fica invisível.

## Armadilhas comuns

- **Confundir sintoma com causa:** "a porta está aberta" não é a vulnerabilidade completa; é um ponto de partida.
- **Achar que scanner é verdade:** um scanner indica suspeitas. A confirmação vem da reprodução no laboratório.
- **Corrigir só o sintoma:** trocar a senha sem resolver a consulta montada com concatenação deixa a porta aberta.
- **Expor tudo na internet:** cada serviço exposto é um caminho a mais para investigar.
- **Tratar hipótese como certeza:** diga o que foi visto e o que ainda precisa ser confirmado.

## Fontes oficiais para aprofundar

- OWASP: https://owasp.org — Top 10 e guias de desenvolvimento seguro.
- MITRE ATT&CK: https://attack.mitre.org — táticas e técnicas de exploração.
- NIST: https://www.nist.gov — fundamentos de segurança e gestão de risco.
- CISA: https://www.cisa.gov — avisos e correções de segurança.

Consulte a fonte oficial da versão ou do produto quando a informação for de versão, lançamento ou correção. Não invente números de CVE nem datas de lançamento a partir da memória.
