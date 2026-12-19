# Mecanismos de governação

A [Grassroots Economics Foundation](https://grassecon.org) (**GEF**) desenvolve, mantém e opera a **[CLC App em funcionamento](https://cosmolocal.credit)** e assegura a supervisão e a coordenação da rede deste serviço aberto ao público. A sua função operacional abrange o software partilhado, os serviços de apoio, as normas da plataforma, a moderação dos catálogos e a coordenação.

Esta supervisão complementa a responsabilidade local: os Emissores respondem pelas promessas dos seus Vales e os Gestores dos Fundos pelos seus Fundos e pelas regras publicadas. As redes compatíveis e os Fundos com governação independente podem adotar diferentes formas jurídicas, sistemas de votação e organizações responsáveis.

A GEF pode aplicar normas mínimas de inclusão ou segurança, moderar conteúdos, restringir funcionalidades da aplicação e coordenar as operações técnicas. Salvo se assumir expressamente outra função num acordo específico, a GEF não é o Emissor de um Vale criado por um utilizador, o Gestor de um Fundo criado por um utilizador, nem garante, seguradora, custodiante, mutuante, mutuária, responsável pelo resgate junto do emissor ou parte numa transação entre utilizadores.

Os [Termos de Serviço](/pt/governance/terms) regem a utilização da aplicação pública e explicam estas responsabilidades em detalhe.

**Direitos de autor do software.** A Grassroots Economics Foundation detém os direitos de autor do software original de CLC. O código-fonte da CLC App é publicado sob a licença [AGPL-3.0](https://github.com/cosmo-local-credit/clc-app/blob/master/LICENSE). O código e os materiais de terceiros mantêm os respetivos direitos e licenças. Os direitos de autor do software, a operação da plataforma e o controlo de um Fundo específico são responsabilidades distintas.

[Conceitos e vocabulário](/pt/introduction/concepts) mapeia esses papéis públicos para a propriedade de contratos, administração por procuração, controle de dependência, moderação do catálogo e receção de taxas.

## Responsabilidade por função

- **Emissores de vales** governam as suas próprias Ofertas. Publicam informações precisas sobre identidade, capacidade, oferta, avaliação, expiração, apresentação, cumprimento, geografia, data, taxa, restrição e recurso, e continuam a ser responsáveis pelo cumprimento desses compromissos.
- **Gestores de Fundos** Reger a admissão, a curadoria dos ativos, a avaliação, os honorários, os limites, o inventário, as reservas, as contribuições, os conflitos, a proveniência, a configuração, as pausas, as atualizações e qualquer mecanismo de atribuição de garantias ou perdas para as suas Fundos.
- **Os administradores de registos e serviços** podem determinar quais os Fundos ou ativos que aparecem num registo e as regras de funcionamento para a descoberta, o encaminhamento, a monitorização, o apoio à liquidez ou outros serviços partilhados. A sua autoridade de serviço não se estende automaticamente aos ativos do agrupamento ou às obrigações de um emitente.
- **Utilizadores** decidir se um emissor, vale, Fundo, Cotação e Transação são aceitáveis e legais para eles. Uma entrada no registo ou listagem de aplicações não é uma garantia ou endosso.

Uma pessoa ou organização pode desempenhar mais de uma função, mas deve revelar cada função e os conflitos e obrigações que a resultam.

## Gestão ao nível do Fundo

Um Gestor do Fundo é responsável pela curadoria, avaliação, limites, comissões, condições de troca, compromissos aceites, política de inventário, disputas locais, processos de reparação e alterações autorizadas à governação do Fundo. A autoridade técnica pode estar distribuída entre o proprietário de `SwapPool`, o administrador do proxy, os controladores de dependências, os signatários de um multisig e os destinatários de comissões; as regras públicas devem identificar esses poderes em vez de os tratar como uma única função.

A reparação dentro de um Fundo permanece sob a sua governação autorizada e as partes responsáveis. Um Gestor pode corrigir uma configuração, suspender uma admissão, tratar uma disputa local ou adotar uma medida corretiva dentro da sua autoridade. Não pode apagar o histórico público de transações nem libertar silenciosamente um emissor da obrigação independente associada ao seu vale.

## Operações a nível da rede

A CLC App e os seus serviços de apoio ajudam os participantes a descobrir Vales, organizar trocas e verificar os resultados. Os operadores são responsáveis pelos seus próprios serviços e por explicar as falhas. A [documentação definitiva do software](https://software.cosmolocal.credit/core-api/), em inglês, descreve os sistemas de apoio e a sua operação.

Um operador pode pausar ou corrigir o seu próprio serviço, atualizar o estado indexado, excluir caminhos não suportados, explicar uma falha e coordenar-se com os Gestores afetados. Essa função operacional não lhe confere autoridade para alterar as regras de um Fundo independente, mover o seu inventário, anular o compromisso de um emissor ou decidir uma disputa local sobre cumprimento.

O roteamento atual iniciado pelo participante também não autoriza o reequilíbrio automático do Fundo. Qualquer serviço de reequilíbrio, compensação, liquidez partilhada, garantia ou seguro exigiria uma autoridade, controlos, partes responsáveis e condições publicadas separados.

## Gestão ao nível dos registos

Um administrador de registro ou catálogo pode abordar listagens incorretas, integridade de identidade e metadados, permissões de registro, status de publicação, falhas de serviço e procedimentos de correção, suspensão ou recurso. Um registo de registo facilita a descoberta; não é em si uma avaliação da capacidade do emitente, garantia de Fundo ou registo do cumprimento.

A correção ou a supressão de uma listagem não reverte uma liquidação na cadeia, não elimina um saldo, não altera a configuração de registo independente de um Fundo nem descarta um compromisso pendente. Esses resultados exigem a autoridade e o processo aplicáveis ao contrato, agrupamento, emitente ou obrigação legal em causa.

As regras regionais de inclusão podem exigir aprovação para novos recursos e alterações. As submissões pendentes ou recusadas não substituem automaticamente uma listagem publicada; a atribuição geográfica de um administrador limita a sua autoridade. Uma dispensa para contas de confiança ou uma regra de publicação automática é uma permissão operacional, não uma recomendação nem uma garantia. A [referência dos recursos](https://software.cosmolocal.credit/core-api/resources-and-visibility), em inglês, descreve o funcionamento atual das autorizações e revisões.

## Provas da rota e responsabilidade

Uma troca encaminhada preserva os limites entre os seus Fundos. Cada Fundo aplica as suas próprias regras e controlos. Um recibo conjunto não reúne a governação dos Fundos nem transfere a responsabilidade de um Emissor para o operador da rota. Para os registos técnicos das transações, consulte a [referência das trocas do software](https://software.cosmolocal.credit/contracts/swaps).

O recibo pode comprovar a seleção da rota, a autorização, o estado da transação, os montantes liquidados e as comissões de cada passo. A apresentação, o cumprimento no mundo real e a quitação exigem provas separadas e permanecem sob a responsabilidade do emissor identificado e do processo aplicável.

## Estruturas de governação responsáveis

Um Fundo, registro ou serviço compatível com o CLC pode ser governado por uma fundação sem fins lucrativos, cooperativa, Fundo comunitário, federação, empresa, multisig, agência pública, conselho institucional, sistema de votação em cadeia ou outra estrutura responsável. Qualquer que seja a estrutura escolhida, os participantes devem ser capazes de determinar:

- que tenha autoridade para tomar e executar decisões;
- a forma como os ativos, emissores e participantes são admitidos, revisados, suspensos ou retirados;
- Como são estabelecidas e alteradas as avaliações, taxas, limites, reservas, garantias e outras configurações materiais;
- quais dependências ou contratos podem ser atualizados, substituídos, suspensos ou fechados permanentemente;
- a forma como os conflitos de interesses são divulgados e tratados;
- quais são os registos, avisos, aprovações e períodos de revisão aplicáveis;
- quais são os poderes de emergência existentes e como é analisada a sua utilização; e
- Como os participantes podem reclamar, sair, migrar ou abordar obrigações não resolvidas.

As regras publicadas devem corresponder às competências disponíveis nos contratos e serviços relevantes. A governação deve manter as decisões relevantes transparentes e auditáveis e não deve descrever a convertibilidade, a liquidez, os rendimentos, os seguros, as reservas ou as garantias de forma mais ampla do que a parte responsável pode realmente fornecer.

## Opções de governação técnica

Quando o voto simbólico for apropriado, uma implementação pode utilizar [OpenZeppelin Governador](https://docs.openzeppelin.com/contracts/4.x/api/governance) contratos e uma interface como a Tally. Outras implementações podem basear-se em aprovações multisig, resoluções de cooperação, decisões do conselho, mandatos de agências públicas ou processos híbridos.

Estas ferramentas são opcionais. A CLC App pública fornece atualmente encaminhamento na mesma cadeia iniciado pelos participantes através do CLC Core, mas isso não implica votação por tokens, reequilíbrio automático, compensação por lotes, seguro partilhado, programas de liquidez de rede nem governação central pela GEF. Cada implementação deve identificar os seus verdadeiros decisores, contratos, prestadores de serviços e políticas.

## Ação da interface e estado na cadeia

Um operador de aplicação ou administrador de registro pode esconder, marcar, suspender ou remover um item de uma interface. Essa ação não impede necessariamente a pausa de um contrato inteligente, a revogação de uma transação concluída, a remoção de um registro público de blockchain, a eliminação de um saldo ou a realização de uma obrigação entre os utilizadores. Os planos de governação devem distinguir os controles de interface das autoridades que existem na cadeia e das obrigações legais que continuam fora da cadeia.

Para um quadro mais amplo, consulte o Livro Branco [Capítulo Mecânica de governação](/pt/white-paper/chapter-11-governance-mechanics).

O **Limite de crédito** de um Fundo regula as trocas de entrada de um Vale, usando os saldos reais acrescidos do montante de entrada. Uma contribuição direta pode elevar os saldos acima do limite; nesse caso não pode entrar mais quantidade desse Vale através de trocas até haver margem suficiente. O Gestor deve analisar saldos inesperados ou não admitidos sem tratar a receção como aprovação, recomendação ou promessa de reembolso. As trocas de saída elegíveis e os levantamentos autorizados ainda podem reduzir o inventário.

O controlo por multissinatura partilha a autoridade sobre o contrato segundo o limiar de assinaturas configurado. Uma proposta não está executada pelo simples facto de ter sido apresentada ou confirmada: verifique o estado de execução. As alterações ao catálogo autorizadas separadamente e as contribuições diretas não exigem automaticamente o mesmo quórum. A responsabilidade do Emissor e a do Gestor continuam distintas do endereço que exerce o controlo técnico.
