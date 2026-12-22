<div align="center">

<img src="assets/banner.pt-BR.svg" alt="A Vida de Telecompras de Ayumu Kasuga: patch em português e para PCs modernos" width="100%">

[English](README.md) • **Português**

[Ofertas do dia](#ofertas-do-dia) • [Como pedir](#como-pedir) • [Manual](#o-manual-que-ela-não-vai-ler) • [Devoluções](#devoluções) • [Letras miúdas](#as-letras-miúdas) • [Equipe](#equipe)

</div>

A Osaka adora comprar pela TV. Ela compra as coisas e nunca lê as instruções.

Em *Osaka Simulator*, um joguinho de desktop de 2003, você cuida do quarto dela e decide o que ela compra. Este patch traduz o jogo para português do Brasil ou inglês e conserta os problemas em PCs modernos, onde às vezes o cabelo dela sumia.

<div align="center">
<img src="assets/tv-ad.pt-BR.png" alt="A Osaka sentada no quarto enquanto a TV anuncia as Orelhas de Macaco por ¥3.500" width="80%">
</div>

<img src="assets/divider.svg" alt="" width="100%">

## Ofertas do dia

| Produto | Preço |
|:--|--:|
| **Cabelo que Não Cai**<br>As partes do corpo não ficam mais invisíveis nem azuis | ~~¥9.800~~ ¥0 |
| **Tela Cheia do Tamanho do Monitor**<br>Usa a resolução da sua tela. O original parava em 1280x1024 | ~~¥45.000~~ ¥0 |
| **Janela Grande em 4:3**<br>1280x960, antes era 1280x1024 | ~~¥3.400~~ ¥0 |
| **95 Produtos que Dá para Ler**<br>Do Kotatsu ao Teletransportador a Jintan | ~~¥198.500~~ ¥0 |
| **Janela que Fica na Tela**<br>A grande costumava abrir com um pedaço para fora | ~~¥2.300~~ ¥0 |
| **Menus em Português**<br>E também a abertura, a legenda da TV, o título do final e as mensagens de erro | ~~¥7.000~~ ¥0 |

As vozes e as músicas continuam em japonês. As piadas por trás dos produtos estão explicadas nas [notas dos produtos](NOTES.md), em inglês.

<div align="center">
<img src="assets/settings.pt-BR.png" alt="O menu de opções em português" width="60%">
</div>

## Como pedir

O jogo não vem na caixa. Você precisa ter a sua cópia da última versão, a que traz "final" no nome. O [fan site do Osaka Simulator](https://osakasimulator.pages.dev/), em inglês, conta mais sobre ele.

1. Baixe o `OsakaPatch.exe` na [página da última versão](../../releases/latest).
2. Coloque o arquivo na pasta do jogo, ao lado do `tsu_han.exe`.
3. Feche o jogo, dê dois cliques no `OsakaPatch.exe`, digite `2` e aperte Enter. Para trocar de idioma, é só rodar de novo.
4. Abra o `tsu_han.exe`.

O patch não mexe no seu save nem nas suas configurações.

## O manual que ela não vai ler

Deixe o jogo aberto. De vez em quando passa um anúncio na TV. Clique nele para comprar o produto antes que o pai da Chiyo perca a paciência. A Osaka usa quando dá vontade, e provavelmente não do jeito certo.

| Faça isto | Para |
|:--|:--|
| Arrastar o meio da janela | Olhar em volta |
| Arrastar a borda de cima | Mover a janela |
| Rodinha do mouse | Aproximar e afastar |
| Shift + botão esquerdo | Continuar aproximando |
| Botão direito | Abrir as opções |

Nas opções, *Balão / Janela / Cheia* é o formato da janela. *Hirahira* quer dizer "esvoaçar", e desligar essa opção deixa algumas roupas no armário.

## Devoluções

O patch guarda os arquivos originais em `original_jp`, dentro da pasta do jogo. Para voltar ao original, abra um terminal na pasta do jogo e rode:

```powershell
.\OsakaPatch.exe --restore
```

## As letras miúdas

- Testado no Windows 10 com placa AMD, em 1920x1080 e escala de 100%. Outras escalas não foram testadas.
- Conferi as imagens dos 95 produtos, mas só vi quatro deles na TV do jogo. Não achei sinal de 16 deles no código, então esses talvez nunca sejam vendidos.
- Três preços estão errados no original japonês, e deixei como estavam. O Travesseiro Adorável é anunciado por ¥4.200 e custa ¥4.800, o Capacete de Obra é anunciado por ¥3.500 e custa ¥350, e o "É um Chapéu, na no da" é anunciado por ¥5.280 e sai de graça.
- Seu antivírus pode reclamar do `OsakaPatch.exe` ou do `tsu_han.exe` modificado. O primeiro é um script em Python empacotado como programa, e o segundo é um programa alterado. Você também pode rodar o script direto, como explico abaixo.
- Para conferir o download, rode `Get-FileHash OsakaPatch.exe` no PowerShell. O resultado tem que ser igual ao SHA-256 ao lado do arquivo na [página da versão](../../releases/latest).
- Se a sua versão do jogo for diferente, o patch para antes de mudar qualquer coisa.
- O [OsakaSimulatorRecomp](https://github.com/carvalho-xx/OsakaSimulatorRecomp), um port separado para Linux e Windows, espera os arquivos originais do jogo. Use uma cópia sem o patch nele.

Se algo parecer errado, [abra uma issue](../../issues/new/choose). Pode escrever em português.

<details>
<summary>Para quem lê instruções</summary>

<br>

Para rodar o script sem o `OsakaPatch.exe`, instale o [Python](https://www.python.org/downloads/) 3.10 ou mais novo, baixe este repositório e abra um terminal nele:

```powershell
python -m pip install pillow
python patch.py "C:\caminho\do\Osaka Simulator" --pt
```

Para mudar uma tradução, edite o `texts.py` e rode de novo. O patch sempre parte dos arquivos originais.

O [README em inglês](README.md) explica como o patch funciona por dentro.

</details>

<img src="assets/divider.svg" alt="" width="100%">

## Equipe

春日歩の通販生活 (*A Vida de Telecompras de Ayumu Kasuga*) foi feito pelo [hirahira.net](http://www.hirahira.net/). A lista completa da equipe está no [README em inglês](README.md#staff).

Kiyohiko Azuma criou *Azumanga Daioh* e a Osaka.

Os controles e o visual desta página vêm do [fan site](https://osakasimulator.pages.dev/) do kemunian.

Patch e tradução por [shwdaniel7](https://github.com/shwdaniel7), com ajuda do Claude.

Este é um projeto de fã, sem ligação com o hirahira.net nem com Kiyohiko Azuma. O jogo e os personagens pertencem aos seus donos. A [licença MIT](LICENSE) vale só para o código deste patch. Por favor, não envie arquivos do jogo nem executáveis modificados para cá, nem nas issues.
