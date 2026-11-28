# Trilha de Segurança Ofensiva — Pentest / Red Team

Esta trilha organiza projetos práticos para construir uma base progressiva em segurança ofensiva. Todos os testes devem ocorrer em máquinas próprias, laboratórios como TryHackMe/CTFs ou ambientes com autorização explícita.

## Princípios de trabalho

- Definir escopo e autorização antes de cada teste.
- Usar alvos intencionalmente vulneráveis ou ambientes próprios.
- Não testar sistemas públicos ou de terceiros sem autorização.
- Registrar objetivo, metodologia, evidências, impacto e correção.
- Nunca publicar credenciais, tokens, IPs públicos de terceiros ou dados pessoais nos relatórios.

## Sequência de projetos

| Etapa | Projeto | Competências | Entrega para o GitHub |
|---|---|---|---|
| 1 | Linux Security Monitor (em evolução) | Linux, Python, logs, SSH, análise de eventos | Código, testes, logs fictícios e relatório |
| 2 | Nmap Lab & Network Mapper | TCP, portas, serviços, descoberta de hosts e interpretação de resultados | Scripts auxiliares, laboratório documentado e exemplos sanitizados |
| 3 | Linux Enumeration Toolkit | Comandos Linux, permissões, usuários, serviços e processos | Checklist/script de enumeração para máquinas próprias |
| 4 | Web Security Lab | HTTP, cookies, sessões, autenticação e OWASP Top 10 | Relatórios de laboratório com evidências e mitigação |
| 5 | Vulnerability Assessment Report | Identificação, validação e priorização de vulnerabilidades | Relatório técnico com severidade, evidência e recomendação |
| 6 | Active Directory Home Lab | Windows, domínio, usuários, grupos, políticas e autenticação | Diagrama do laboratório e exercícios controlados |
| 7 | Red Team Mini-Engagement | Planejamento, escopo, reconhecimento, validação e relatório | Simulação completa em laboratório, com regras de engajamento |

## Critérios para considerar um projeto concluído

1. README em português com objetivo, escopo e ambiente utilizado.
2. Passos reproduzíveis para montar o laboratório.
3. Evidências fictícias ou anonimizadas.
4. Resultado explicado em linguagem técnica clara.
5. Riscos, limitações e recomendações de correção.
6. Testes automatizados quando fizer sentido.

## Próximos passos recomendados

- Finalizar testes e documentação do Linux Security Monitor.
- Realizar um laboratório de Nmap no TryHackMe ou em uma rede virtual própria.
- Documentar enumeração Linux em uma máquina intencionalmente vulnerável.
- Avançar para segurança web e depois Active Directory.

## Registro de progresso

- [x] Etapa 1 — primeira versão do Linux Security Monitor publicada.
- [ ] Etapa 1 — análise de falhas repetidas, testes e documentação.
- [ ] Etapa 2 — Nmap Lab & Network Mapper.
- [ ] Etapa 3 — Linux Enumeration Toolkit.
- [ ] Etapa 4 — Web Security Lab.
- [ ] Etapa 5 — Vulnerability Assessment Report.
- [ ] Etapa 6 — Active Directory Home Lab.
- [ ] Etapa 7 — Red Team Mini-Engagement.
