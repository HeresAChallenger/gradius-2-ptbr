# Gradius 2 / Nemesis 2 (MSX): tradução não oficial para português do Brasil

Tradução de fãs de **Gradius 2** (Konami, 1987, MSX, RC-751), lançado na Europa como **Nemesis 2**. Traz acentos e cedilha, com letras no estilo da Konami.

Há dois patches: um para a **ROM original** e outro para a **edição modificada por Victor Martinez**.

> **Status: beta 1.** Os textos estão traduzidos, mas o jogo ainda não foi jogado inteiro em português. Se você jogar, [relate o que encontrar](../../issues/new/choose).

## O que foi traduzido

- A história completa: prefácio, abertura, diálogos do meio do jogo e final, a partir do texto japonês
- Título, escolha de jogadores, avisos, fim de jogo e continuação
- Barra de poderes, como VELOZ, MÍSSIL, LANÇA-CHAMAS e CAMPO DE FORÇA
- Placar: MÁX no lugar de HI

**O patch também muda a versão regional.** No jogo original, só um MSX japonês mostra o logotipo GRADIUS 2 e a história completa; nos outros aparecem NEMESIS 2 e uma história com cenas a menos. Com o patch, todo MSX mostra GRADIUS 2 e a história completa.

Continuam em inglês os letreiros desenhados no painel da tela da nave Metalion. Os códigos secretos que o jogador digita também não mudaram.

## O que você precisa

Um arquivo da ROM, feito a partir do seu próprio cartucho. **Este repositório não contém o jogo**, e pedidos de ROM serão fechados.

| | Tamanho | SHA-256 |
|---|---|---|
| ROM original | 131.072 bytes | `227113f94d9900cb48d2f9e88627224dd8cc3d9504614a01e94cf6b23ba508dc` |
| Original em português (beta 1) | 131.072 bytes | `6ad2fce33d0f891e885ad9b063117e112b5afef2419977d3cdd4da7cacd3d69b` |
| Edição de Victor Martinez | 262.144 bytes | `976cd6d9d2c0adf8506c5b0d4338a75fb32dbb402839d73536906944e77a735d` |
| Edição de Victor Martinez em português (beta 1) | 262.144 bytes | `92023e65cb4fc1aa0abf62a28ac692876a56bd51b11608b795c8eaf7d2b0123a` |

A versão beta do jogo, que também circula, não serve.

## Como aplicar

1. Baixe o patch da sua ROM: [`Gradius2-ptbr-beta1-original.bps`](patch/Gradius2-ptbr-beta1-original.bps) ou [`Gradius2-ptbr-beta1-victor-martinez.bps`](patch/Gradius2-ptbr-beta1-victor-martinez.bps).
2. Abra o [Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/) no navegador ou o Floating IPS (Flips) no computador. O Lunar IPS não abre arquivos BPS.
3. Escolha a ROM sem tradução e o patch, e salve o resultado com outro nome.

Se o programa avisar que a ROM não confere, compare o SHA-256 dela com o da tabela.

## Como jogar

**openMSX e blueMSX:** abra a ROM nova como cartucho e escolha o mapper **Konami SCC**.

**MiSTer FPGA (core MSX):** copie a ROM nova para a pasta de jogos do core e use as mesmas opções da ROM sem tradução.

**Cartucho flash:** use as mesmas opções da ROM sem tradução. O tamanho e o mapper não mudaram.

O CRC32 das ROMs em português é igual ao das ROMs de partida (`DB847B2B` na original e `8BCAC639` na edição de Victor Martinez). Isso é proposital, porque o MiSTer usa esse número para reconhecer o jogo. Para distinguir as versões, use o SHA-256.

## O que já foi conferido

| Parte | Situação |
|---|---|
| Título, abertura, avisos e fim de jogo | Vistos no openMSX |
| Barra de poderes | Vista em parte no openMSX |
| Cenas do meio e do fim | Vistas no openMSX, indo direto para cada tela |
| Partida do começo ao fim | Ainda não feita |
| MiSTer FPGA, MSX real e cartucho flash | Ainda sem teste registrado |

## Encontrou um erro?

[Abra um relato](../../issues/new/choose) se vir erro de português, texto cortado ou travamento. Mande uma foto da tela e diga em que parte do jogo estava. Para propor a correção você mesmo, leia o [CONTRIBUTING.md](CONTRIBUTING.md).

## Créditos e aviso legal

**Projeto e curadoria:** Rafael "Riris" Barbosa ([@HeresAChallenger](https://github.com/HeresAChallenger)).

**Coautoria:** Claude (Anthropic), que fez a maior parte do trabalho técnico e da tradução.

**Edição modificada:** Victor Martinez. Esta tradução não é oficial dessa edição.

Gradius e Nemesis pertencem à Konami. Este é um projeto de fãs, gratuito, sem fins comerciais e sem vínculo com a Konami nem apoio dela.

As ferramentas têm [licença MIT](LICENSE). A licença não cobre o jogo, nem a tradução dos textos dele.
