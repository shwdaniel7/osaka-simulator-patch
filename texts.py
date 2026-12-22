"""Every text the patch draws, in each language. To add a language, add a column to ITEMS and a dict to LANGS."""

# price|English|Português, in the order of the TV_ITEM images
ITEMS = """\
15,800|Kotatsu|Kotatsu
9,800|Body Blade|Lâmina Fitness
1,980|Domohorn Twinkle|Domohorn Twinkle
19,800|Punching Bag|Saco de Pancada
9,800|Bust Enhancer|Aumentador de Busto
4,200|Lovely Pillow|Travesseiro Adorável
7,800|Sword of Light|Espada de Luz
45,000|Ginger|Ginger
5,980|Super Long-Reach Pruner|Tesoura de Poda Superlonga
3,200|Straw Hat|Chapéu de Palha
4,900|Nurse Cap|Touca de Enfermeira
5,800|Feel Like a Maid|Me Sentindo uma Maid
2,400|Black-Rimmed Glasses|Óculos de Aro Preto
3,500|Cat Ears|Orelhas de Gato
3,500|Bear Ears|Orelhas de Urso
3,500|Bunny Ears|Orelhas de Coelho
7,000|Asuka Ears|Orelhas da Asuka
5,000|Kitty Tail|Rabinho de Gato
26,000|Vibration Machine|Máquina Treme-Treme
4,500|High-Sensitivity! Yokai Antenna|Antena Yokai Supersensível!
5,300|Eyeball Dad|Papai Globo Ocular
1,980|Magical! Shampoo Hat|Chapéu de Banho Mágico!
2,350|Star★Glasses|Óculos★Estrela
29,800|Android Sensor|Sensor de Androide
14,000|Angel's Cast Halo|Auréola Fundida de Anjo
13,500|Gray Wings|Asas Cinzentas
12,500|Jintan-Powered Teleporter|Teletransportador a Jintan
2,850|Deluxe Kitchen Knife|Faca de Cozinha de Luxo
2,200|Iron-Rich Frying Pan|Frigideira Rica em Ferro
3,200|Deep Pot|Panela Funda
2,500|Chiyo Pigtails|Chiquinhas da Chiyo
3,800|Detachable-Handle Pan|Frigideira de Cabo Removível
26,000|Conga|Conga
350|Mandarin Orange|Tangerina
1,980|La-d-le|Con-cha
2,300|Teacup|Xícara de Chá
3,400|Dad Hat|Chapéu do Papai
3,500|Monkey Ears|Orelhas de Macaco
5,200|Monkey Tail|Rabo de Macaco
5,280|It's a Hat, na no da|É um Chapéu, na no da
6,200|Anti-Alien Hat|Chapéu Antialienígena
1,670|Summer Hat|Chapéu de Verão
2,450|Spiral Pigtails|Chiquinhas em Espiral
3,500|Hard Hat|Capacete de Obra
1,200|Cool Wind Chime|Sino dos Ventos Refrescante
25,000|Mini Fridge|Frigobar
9,800|Ion Fan|Ventilador Iônico
580|Manga|Mangá
3,400|Vinyl Pool|Piscina de Plástico
15,800|Shaved Ice Maker|Máquina de Raspadinha
300|Special Ice Cream|Sorvete Especial
150|Ice Pop|Picolé
450|Extra-Rich Milk|Leite Extracremoso
2,800|Primeval Meat|Carne Pré-Histórica
250|Melo~n Bread|Pão de Melã~o
300|Chunky Anpan|Anpan com Pedacinhos
12,800|Summer Dress|Vestido de Verão
4,300|Teal Hat|Chapéu Verde-Azulado
12,800|Orange Dress|Vestido Laranja
5,600|Manga Artist's Hat|Boina de Mangaká
24,000|Two-Piece Swimsuit|Maiô de Duas Peças
198,500|Rangefinder Camera|Câmera Telemétrica
3,200|Sleepy Pajamas|Pijama Boa-Noite
4,500|Red Tracksuit|Agasalho Vermelho
5,600|Kung Fu Tracksuit|Agasalho de Kung Fu
8,500|Feel Like a Cheerleader|Me Sentindo Líder de Torcida
75,000|Yamayuri Uniform|Uniforme Yamayuri
45,300|Magic Academy Uniform|Uniforme da Escola de Magia
35,000|Easygoing High Uniform|Uniforme do Colégio Sossego
67,000|Momo Outfit|Roupa da Momo
98,500|Little Devil Outfit|Roupa da Diabinha
9,800|Tutu|Tutu
7,500|Leotard|Collant
5,600|Pink One-Piece Swimsuit|Maiô Rosa
6,500|Green Bikini|Biquíni Verde
3,780|Gym Wear: Bloomers|Educação Física: Bloomer
3,500|Gym Wear: Spats|Educação Física: Bermuda
7,500|Brown Bikini|Biquíni Marrom
5,600|School Swimsuit|Maiô Escolar
6,980|Exercise Wear|Roupa de Academia
32,000|Wind-Power Henshin Belt DX|Cinto Henshin Eólico DX
3,200|Little Devil Bat Wings|Asas de Morcego da Diabinha
2,300|Little Devil Bracelet (R)|Pulseira da Diabinha (D)
4,500|Little Devil Choker|Gargantilha da Diabinha
1,800|Red Hood|Chapeuzinho Vermelho
150|Poor Man's Antenna|Antena de Pobre
8,300|Witch Hat|Chapéu de Bruxa
7,000|Ayanami Ears|Orelhas da Ayanami
7,800|Momo Radar|Radar da Momo
12,500|Kosmos Headgear|Headgear da Kosmos
3,000|Little Devil Pigtails w/ Skulls!|Chiquinhas Diabinha c/ Caveira!
1,600|Ribbon Straight from Heaven|Fita que Parece Vinda do Céu
5,300|Actually Amazing Diabolo|Pensando Bem, Que Diabolô!
7,500|Moisturizing Ion Dryer|Secador Hidratante com Íons
2,300|Little Devil Bracelet (L)|Pulseira da Diabinha (E)
""".splitlines()

LANGS = {
    "en": dict(
        column=1, thousands=",",
        settings="Settings", resolution="Resolution", shape="Shape", lock="Lock position", top="Always on top",
        camera="Auto camera", hirahira="Hirahira", sound="Sound", sizes=("L", "M", "S"), off_on=("Off", "On"),
        shapes=(("Bubble", -7), ("Rect", 0), ("Full", 0)),  # text, shift in pixels when it is too wide to be centred on its button
        money="Money", completion="Completion", initialize="initialize", quit="quit", ok="ok", confirm="ok", cancel="cancel",
        quit_question="Quit game?", reset_question=("Reset settings", "and purchases?", "(from next launch)"),
        caption=("Ayumu Kasuga's", "Mail-Order Life"), title="Ayumu Kasuga's Mail-Order Life", splash="Ayumu's Mail-Order Life",
        # The game shows these with the PC's own code page, so only plain ASCII is safe
        window="Ayumu's Mail Order", start_error="Start error",
        start_failed="Failed to start.\n\nThe settings file will be reset.",
        files_missing="Files needed to start could not be loaded.\n\nIf you only have the update patch,\n"
                      "you also need the main program.\n\nSee http://www.hirahira.net/",
        tray_exit="E&xit"),
    "pt": dict(
        column=2, thousands=".",
        settings="Opções", resolution="Resolução", shape="Forma", lock="Travar posição", top="Sempre visível",
        camera="Câmera auto", hirahira="Hirahira", sound="Som", sizes=("G", "M", "P"), off_on=("Não", "Sim"),
        shapes=(("Balão", -9), ("Janela", 1), ("Cheia", 12)),
        money="Saldo", completion="Progresso", initialize="resetar", quit="sair", ok="ok", confirm="sim", cancel="não",
        quit_question="Sair do jogo?", reset_question=("Apagar opções", "e compras?", "(ao abrir de novo)"),
        caption=("A Vida de Telecompras", "de Ayumu Kasuga"), title="A Vida de Telecompras de Ayumu Kasuga", splash="As Telecompras da Ayumu",
        window="Compras da Ayumu", start_error="Erro",
        start_failed="Falha ao iniciar.\n\nOs ajustes voltam ao original.",
        files_missing="Faltam arquivos para abrir o jogo.\n\nSe baixou apenas o patch de update,\n"
                      "precisa ter o jogo principal.\n\nVeja http://www.hirahira.net/",
        tray_exit="&Sair"),
}
